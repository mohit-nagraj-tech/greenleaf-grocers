
import os
import sqlite3
from datetime import date, datetime
from decimal import Decimal

from sqlalchemy import text

from app import create_app, db
from app.models import User, Supplier, Product, Sale, SaleItem

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
SQLITE_PATH = os.path.join(BASE_DIR, "greenleaf.db")


def main():
    if not os.path.exists(SQLITE_PATH):
        raise FileNotFoundError("Local greenleaf.db not found.")

    app = create_app()

    with app.app_context():

        if db.engine.dialect.name != "postgresql":
            raise RuntimeError(
                "DATABASE_URL is not pointing to PostgreSQL."
            )

        models = [User, Supplier, Product, Sale, SaleItem]

        # Prevent duplicate migration
        for model in models:
            if db.session.query(model).count() > 0:
                raise RuntimeError(
                    f"Neon table {model.__tablename__} is not empty. "
                    "Migration stopped."
                )

        # Read local SQLite records
        connection = sqlite3.connect(SQLITE_PATH)
        connection.row_factory = sqlite3.Row

        try:
            data = {
                "user": [dict(r) for r in connection.execute(
                    'SELECT * FROM "user"'
                ).fetchall()],

                "supplier": [dict(r) for r in connection.execute(
                    'SELECT * FROM "supplier"'
                ).fetchall()],

                "product": [dict(r) for r in connection.execute(
                    'SELECT * FROM "product"'
                ).fetchall()],

                "sale": [dict(r) for r in connection.execute(
                    'SELECT * FROM "sale"'
                ).fetchall()],

                "sale_item": [dict(r) for r in connection.execute(
                    'SELECT * FROM "sale_item"'
                ).fetchall()]
            }

        finally:
            connection.close()

        print("\n--- Local Database Records ---")

        for table, rows in data.items():
            print(f"{table}: {len(rows)}")

        # Check foreign-key references
        local_product_ids = {
            row["id"] for row in data["product"]
        }

        referenced_product_ids = {
            row["product_id"]
            for row in data["sale_item"]
            if row["product_id"] is not None
        }

        missing_product_ids = sorted(
            referenced_product_ids - local_product_ids
        )

        local_sale_ids = {
            row["id"] for row in data["sale"]
        }

        referenced_sale_ids = {
            row["sale_id"]
            for row in data["sale_item"]
            if row["sale_id"] is not None
        }

        missing_sale_ids = sorted(
            referenced_sale_ids - local_sale_ids
        )

        print("\n--- Foreign Key Diagnosis ---")
        print("Missing product IDs:", missing_product_ids)
        print("Missing sale IDs:", missing_sale_ids)

        # Add an archived record for the deleted product
        if missing_product_ids == [4]:
            data["product"].append({
                "id": 4,
                "name": "Archived Product #4",
                "category": "Archived",
                "unit_price": Decimal("15.00"),
                "stock_qty": 0,
                "reorder_level": 0,
                "expiry_date": None
            })

            print("\nArchived Product #4 added to migration data.")

        elif missing_product_ids:
            raise RuntimeError(
                "Unexpected missing product IDs. "
                "Migration stopped for safety."
            )

        if missing_sale_ids:
            raise RuntimeError(
                "Missing sale references detected. Migration stopped."
            )

        try:
            # Convert SQLite values to PostgreSQL-compatible values
            for row in data["product"]:
                if row["expiry_date"]:
                    if isinstance(row["expiry_date"], str):
                        row["expiry_date"] = date.fromisoformat(
                            row["expiry_date"]
                        )

                row["unit_price"] = Decimal(
                    str(row["unit_price"])
                )

            for row in data["sale"]:
                if row["sale_date"]:
                    if isinstance(row["sale_date"], str):
                        row["sale_date"] = datetime.fromisoformat(
                            row["sale_date"]
                        )

                row["total_amount"] = Decimal(
                    str(row["total_amount"])
                )

            for row in data["sale_item"]:
                row["price"] = Decimal(str(row["price"]))

            # Insert records in foreign-key order
            if data["user"]:
                db.session.execute(
                    User.__table__.insert(), data["user"]
                )

            if data["supplier"]:
                db.session.execute(
                    Supplier.__table__.insert(), data["supplier"]
                )

            if data["product"]:
                db.session.execute(
                    Product.__table__.insert(), data["product"]
                )

            if data["sale"]:
                db.session.execute(
                    Sale.__table__.insert(), data["sale"]
                )

            if data["sale_item"]:
                db.session.execute(
                    SaleItem.__table__.insert(), data["sale_item"]
                )

            # Commit migrated records
            db.session.commit()

            # Reset PostgreSQL ID sequences
            for table in [
                "user", "supplier", "product", "sale", "sale_item"
            ]:
                db.session.execute(
                    text(f"""
                        SELECT setval(
                            pg_get_serial_sequence('"{table}"', 'id'),
                            COALESCE(MAX(id), 1),
                            MAX(id) IS NOT NULL
                        )
                        FROM "{table}"
                    """)
                )

            db.session.commit()

            print("\n--- Migration Successful ---")
            print("\nNeon Database Verification:")

            for model in models:
                count = db.session.query(model).count()
                print(f"{model.__tablename__}: {count}")

            print("\nAll records transferred successfully!")

        except Exception:
            db.session.rollback()
            raise

        finally:
            db.session.remove()


if __name__ == "__main__":
    main()
