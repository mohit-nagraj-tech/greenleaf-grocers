
from datetime import datetime, date, timedelta
from decimal import Decimal, InvalidOperation
import csv
import io

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    make_response
)

from flask_login import (
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import check_password_hash

from app.models import User, Product, Supplier, Sale, SaleItem
from app import db


main = Blueprint("main", __name__)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@main.route("/")
def home():
    return redirect(url_for("main.login"))


# --------------------------------------------------
# LOGIN
# --------------------------------------------------

@main.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for("main.dashboard"))

        flash("Invalid username or password")

    return render_template("login.html")


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

@main.route("/dashboard")
@login_required
def dashboard():

    today = date.today()
    seven_days_ago = today - timedelta(days=6)

    # Total Products
    total_products = Product.query.count()

    # Low Stock Products
    low_stock_count = Product.query.filter(
        Product.stock_qty <= Product.reorder_level
    ).count()

    # Total Inventory Value
    inventory_value = db.session.query(
        db.func.sum(Product.unit_price * Product.stock_qty)
    ).scalar() or 0

    # Total Sales Revenue
    total_revenue = db.session.query(
        db.func.sum(Sale.total_amount)
    ).scalar() or 0

    # Total Bills
    total_bills = Sale.query.count()

    # Sales for Last 7 Days
    daily_sales = db.session.query(
        db.func.date(Sale.sale_date).label("sale_day"),
        db.func.sum(Sale.total_amount).label("revenue")
    ).filter(
        db.func.date(Sale.sale_date) >= seven_days_ago,
        db.func.date(Sale.sale_date) <= today
    ).group_by(
        db.func.date(Sale.sale_date)
    ).all()

    sales_dict = {
        str(row.sale_day): float(row.revenue)
        for row in daily_sales
    }

    sales_labels = []
    sales_values = []

    for i in range(7):

        current_day = seven_days_ago + timedelta(days=i)

        sales_labels.append(current_day.strftime("%d %b"))

        sales_values.append(
            sales_dict.get(current_day.isoformat(), 0)
        )

    # Inventory by Category
    category_stock = db.session.query(
        Product.category,
        db.func.sum(Product.stock_qty).label("total_stock")
    ).group_by(
        Product.category
    ).all()

    category_labels = [
        row.category or "Uncategorized"
        for row in category_stock
    ]

    category_values = [
        int(row.total_stock or 0)
        for row in category_stock
    ]

    # Recent Sales
    recent_sales = Sale.query.order_by(
        Sale.sale_date.desc()
    ).limit(5).all()

    return render_template(
        "dashboard.html",
        user=current_user,
        total_products=total_products,
        low_stock_count=low_stock_count,
        inventory_value=inventory_value,
        total_revenue=total_revenue,
        total_bills=total_bills,
        sales_labels=sales_labels,
        sales_values=sales_values,
        category_labels=category_labels,
        category_values=category_values,
        recent_sales=recent_sales,
        today_date=datetime.now().strftime("%d %b %Y")
    )


# --------------------------------------------------
# LOGOUT
# --------------------------------------------------

@main.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(url_for("main.login"))


# --------------------------------------------------
# PRODUCT MANAGEMENT
# --------------------------------------------------

@main.route("/products")
@login_required
def products():

    search = request.args.get("search", "")

    all_products = Product.query.filter(
        db.or_(
            Product.name.ilike(f"%{search}%"),
            Product.category.ilike(f"%{search}%")
        )
    ).all()

    return render_template(
        "products.html",
        products=all_products,
        search=search
    )


# --------------------------------------------------
# ADD PRODUCT
# --------------------------------------------------

@main.route("/add-product", methods=["GET", "POST"])
@login_required
def add_product():

    if request.method == "POST":

        name = request.form.get("name")
        category = request.form.get("category")
        unit_price = request.form.get("unit_price")
        stock_qty = request.form.get("stock_qty")
        reorder_level = request.form.get("reorder_level")
        expiry_date_text = request.form.get("expiry_date")

        expiry_date = (
            date.fromisoformat(expiry_date_text)
            if expiry_date_text else None
        )

        new_product = Product(
            name=name,
            category=category,
            unit_price=unit_price,
            stock_qty=stock_qty,
            reorder_level=reorder_level,
            expiry_date=expiry_date
        )

        db.session.add(new_product)
        db.session.commit()

        flash("Product added successfully!")

        return redirect(url_for("main.products"))

    return render_template("add_product.html")


# --------------------------------------------------
# EDIT PRODUCT
# --------------------------------------------------

@main.route("/edit-product/<int:product_id>", methods=["GET", "POST"])
@login_required
def edit_product(product_id):

    product = Product.query.get_or_404(product_id)

    if request.method == "POST":

        product.name = request.form.get("name")
        product.category = request.form.get("category")
        product.unit_price = request.form.get("unit_price")
        product.stock_qty = request.form.get("stock_qty")
        product.reorder_level = request.form.get("reorder_level")

        expiry_date_text = request.form.get("expiry_date")

        product.expiry_date = (
            date.fromisoformat(expiry_date_text)
            if expiry_date_text else None
        )

        db.session.commit()

        flash("Product updated successfully!")

        return redirect(url_for("main.products"))

    return render_template(
        "edit_product.html",
        product=product
    )


# --------------------------------------------------
# DELETE PRODUCT
# --------------------------------------------------

@main.route("/delete-product/<int:product_id>", methods=["POST"])
@login_required
def delete_product(product_id):

    product = Product.query.get_or_404(product_id)

    # Prevent deleting products linked to sales history
    existing_sale = SaleItem.query.filter_by(
        product_id=product.id
    ).first()

    if existing_sale:

        flash(
            "This product cannot be deleted because it exists in sales records."
        )

        return redirect(url_for("main.products"))

    db.session.delete(product)
    db.session.commit()

    flash("Product deleted successfully!")

    return redirect(url_for("main.products"))


# --------------------------------------------------
# ADD SUPPLIER
# --------------------------------------------------

@main.route("/add-supplier", methods=["GET", "POST"])
@login_required
def add_supplier():

    if request.method == "POST":

        name = request.form.get("name")
        phone = request.form.get("phone")
        email = request.form.get("email")

        new_supplier = Supplier(
            name=name,
            phone=phone,
            email=email
        )

        db.session.add(new_supplier)
        db.session.commit()

        flash("Supplier added successfully!")

        return redirect(url_for("main.suppliers"))

    return render_template("add_supplier.html")


# --------------------------------------------------
# VIEW SUPPLIERS
# --------------------------------------------------

@main.route("/suppliers")
@login_required
def suppliers():

    all_suppliers = Supplier.query.all()

    return render_template(
        "suppliers.html",
        suppliers=all_suppliers
    )


# --------------------------------------------------
# EDIT SUPPLIER
# --------------------------------------------------

@main.route("/edit-supplier/<int:supplier_id>", methods=["GET", "POST"])
@login_required
def edit_supplier(supplier_id):

    supplier = Supplier.query.get_or_404(supplier_id)

    if request.method == "POST":

        supplier.name = request.form.get("name")
        supplier.phone = request.form.get("phone")
        supplier.email = request.form.get("email")

        db.session.commit()

        flash("Supplier updated successfully!")

        return redirect(url_for("main.suppliers"))

    return render_template(
        "edit_supplier.html",
        supplier=supplier
    )


# --------------------------------------------------
# DELETE SUPPLIER
# --------------------------------------------------

@main.route("/delete-supplier/<int:supplier_id>", methods=["POST"])
@login_required
def delete_supplier(supplier_id):

    supplier = Supplier.query.get_or_404(supplier_id)

    db.session.delete(supplier)
    db.session.commit()

    flash("Supplier deleted successfully!")

    return redirect(url_for("main.suppliers"))


# --------------------------------------------------
# INVENTORY MANAGEMENT
# --------------------------------------------------

@main.route("/inventory")
@login_required
def inventory():

    low_stock_products = Product.query.filter(
        Product.stock_qty <= Product.reorder_level
    ).all()

    today = date.today()
    next_30_days = today + timedelta(days=30)

    expiring_products = Product.query.filter(
        Product.expiry_date >= today,
        Product.expiry_date <= next_30_days
    ).all()

    return render_template(
        "inventory.html",
        low_stock_products=low_stock_products,
        expiring_products=expiring_products
    )


# --------------------------------------------------
# BILLING PAGE
# --------------------------------------------------

@main.route("/billing")
@login_required
def billing():

    all_products = Product.query.filter(
        Product.stock_qty > 0
    ).all()

    return render_template(
        "billing.html",
        products=all_products
    )


# --------------------------------------------------
# CREATE BILL
# --------------------------------------------------

@main.route("/create-bill", methods=["POST"])
@login_required
def create_bill():

    product_ids = request.form.getlist("product_id")
    quantities = request.form.getlist("quantity")

    bill_items = []
    total_amount = Decimal("0.00")

    for product_id, quantity in zip(product_ids, quantities):

        if not product_id and not quantity:
            continue

        if not product_id or not quantity:

            flash("Please select a product and enter its quantity.")

            return redirect(url_for("main.billing"))

        try:
            product_id = int(product_id)
            quantity = int(quantity)

        except (ValueError, TypeError):

            flash("Invalid product or quantity.")

            return redirect(url_for("main.billing"))

        if quantity <= 0:

            flash("Quantity must be greater than zero.")

            return redirect(url_for("main.billing"))

        product = db.session.get(Product, product_id)

        if not product:

            flash("Selected product not found.")

            return redirect(url_for("main.billing"))

        if quantity > product.stock_qty:

            flash(f"Insufficient stock for {product.name}!")

            return redirect(url_for("main.billing"))

        item_total = Decimal(str(product.unit_price)) * quantity

        bill_items.append((product, quantity, item_total))

        total_amount += item_total

    if not bill_items:

        flash("Please add at least one product.")

        return redirect(url_for("main.billing"))

    try:

        new_sale = Sale(
            total_amount=total_amount,
            user_id=current_user.id
        )

        db.session.add(new_sale)
        db.session.flush()

        for product, quantity, item_total in bill_items:

            sale_item = SaleItem(
                sale_id=new_sale.id,
                product_id=product.id,
                quantity=quantity,
                price=product.unit_price
            )

            product.stock_qty -= quantity

            db.session.add(sale_item)

        db.session.commit()

        flash("Bill created successfully!")

        return redirect(
            url_for("main.bill_receipt", sale_id=new_sale.id)
        )

    except Exception:

        db.session.rollback()

        flash("Something went wrong while creating the bill.")

    return redirect(url_for("main.billing"))


# --------------------------------------------------
# BILL RECEIPT
# --------------------------------------------------

@main.route("/bill/<int:sale_id>")
@login_required
def bill_receipt(sale_id):

    sale = Sale.query.get_or_404(sale_id)

    sale_items = SaleItem.query.filter_by(
        sale_id=sale.id
    ).all()

    receipt_items = []

    for item in sale_items:

        product = db.session.get(Product, item.product_id)

        receipt_items.append((product, item))

    return render_template(
        "receipt.html",
        sale=sale,
        receipt_items=receipt_items
    )


# --------------------------------------------------
# SALES HISTORY
# --------------------------------------------------

@main.route("/sales-history")
@login_required
def sales_history():

    all_sales = Sale.query.order_by(
        Sale.sale_date.desc()
    ).all()

    return render_template(
        "sales_history.html",
        sales=all_sales
    )


# --------------------------------------------------
# SALES REPORTS
# --------------------------------------------------

@main.route("/sales-reports")
@login_required
def sales_reports():

    # Total Revenue
    total_sales = db.session.query(
        db.func.sum(Sale.total_amount)
    ).scalar() or 0

    # Total Bills
    total_bills = Sale.query.count()

    # Daily Revenue
    daily_sales = db.session.query(
        db.func.date(Sale.sale_date).label("sale_day"),
        db.func.sum(Sale.total_amount).label("revenue")
    ).group_by(
        db.func.date(Sale.sale_date)
    ).order_by(
        db.func.date(Sale.sale_date).desc()
    ).all()

    # Monthly Revenue - SQLite and PostgreSQL compatible
    if db.engine.dialect.name == "postgresql":
        month_expression = db.func.to_char(
            Sale.sale_date, "YYYY-MM"
        )
    else:
        month_expression = db.func.strftime(
            "%Y-%m", Sale.sale_date
        )

    monthly_sales = db.session.query(
        month_expression.label("sale_month"),
        db.func.sum(Sale.total_amount).label("revenue")
    ).group_by(
        month_expression
    ).order_by(
        month_expression.desc()
    ).all()

    return render_template(
        "sales_reports.html",
        total_sales=total_sales,
        total_bills=total_bills,
        daily_sales=daily_sales,
        monthly_sales=monthly_sales
    )


# --------------------------------------------------
# ANALYTICS DASHBOARD
# --------------------------------------------------

@main.route("/analytics")
@login_required
def analytics():

    # Top 10 Best-Selling Products
    top_products = db.session.query(
        Product.name,
        db.func.sum(SaleItem.quantity).label("total_quantity")
    ).join(
        SaleItem,
        Product.id == SaleItem.product_id
    ).group_by(
        Product.id,
        Product.name
    ).order_by(
        db.func.sum(SaleItem.quantity).desc()
    ).limit(10).all()

    # Sales by Category
    category_sales = db.session.query(
        Product.category,
        db.func.sum(
            SaleItem.quantity * SaleItem.price
        ).label("total_revenue")
    ).join(
        SaleItem,
        Product.id == SaleItem.product_id
    ).group_by(
        Product.category
    ).all()

    # Prepare Product Chart Data
    product_labels = [
        product.name
        for product in top_products
    ]

    product_values = [
        product.total_quantity
        for product in top_products
    ]

    # Prepare Category Chart Data
    category_labels = [
        category.category or "Uncategorized"
        for category in category_sales
    ]

    category_values = [
        float(category.total_revenue or 0)
        for category in category_sales
    ]

    return render_template(
        "analytics.html",
        top_products=top_products,
        category_sales=category_sales,
        product_labels=product_labels,
        product_values=product_values,
        category_labels=category_labels,
        category_values=category_values
    )


# --------------------------------------------------
# EXPORT PRODUCTS TO CSV
# --------------------------------------------------

@main.route("/export-products")
@login_required
def export_products():

    products = Product.query.all()

    output = io.StringIO()

    writer = csv.writer(output)

    # CSV Headers
    writer.writerow([
        "ID",
        "Product Name",
        "Category",
        "Unit Price",
        "Stock Quantity",
        "Reorder Level",
        "Expiry Date"
    ])

    # Product Data
    for product in products:

        writer.writerow([
            product.id,
            product.name,
            product.category,
            product.unit_price,
            product.stock_qty,
            product.reorder_level,
            product.expiry_date
        ])

    response = make_response(output.getvalue())

    response.headers["Content-Disposition"] = (
        "attachment; filename=greenleaf_products.csv"
    )

    response.headers["Content-Type"] = "text/csv"

    return response


# --------------------------------------------------
# IMPORT PRODUCTS FROM CSV
# --------------------------------------------------

@main.route("/import-products", methods=["POST"])
@login_required
def import_products():

    file = request.files.get("file")

    if not file or file.filename == "":

        flash("Please select a CSV file.")

        return redirect(url_for("main.products"))

    try:

        content = file.stream.read().decode("utf-8-sig")

        reader = csv.DictReader(io.StringIO(content))

        required_columns = [
            "Product Name",
            "Category",
            "Unit Price",
            "Stock Quantity",
            "Reorder Level",
            "Expiry Date"
        ]

        if not reader.fieldnames or not all(
            column in reader.fieldnames
            for column in required_columns
        ):

            flash("Invalid CSV file format.")

            return redirect(url_for("main.products"))

        imported_products = []

        for row in reader:

            name = (row.get("Product Name") or "").strip()
            category = (row.get("Category") or "").strip()

            if not name:

                raise ValueError("Product name cannot be empty.")

            unit_price = Decimal(row["Unit Price"].strip())
            stock_qty = int(row["Stock Quantity"].strip())
            reorder_level = int(row["Reorder Level"].strip())

            expiry_text = (row.get("Expiry Date") or "").strip()

            expiry_date = (
                date.fromisoformat(expiry_text)
                if expiry_text else None
            )

            if unit_price < 0 or stock_qty < 0 or reorder_level < 0:

                raise ValueError(
                    "Price and stock values cannot be negative."
                )

            product = Product(
                name=name,
                category=category,
                unit_price=unit_price,
                stock_qty=stock_qty,
                reorder_level=reorder_level,
                expiry_date=expiry_date
            )

            imported_products.append(product)

        if not imported_products:

            flash("The CSV file does not contain any products.")

            return redirect(url_for("main.products"))

        db.session.add_all(imported_products)

        db.session.commit()

        flash(
            f"{len(imported_products)} products imported successfully!"
        )

    except (
        ValueError,
        InvalidOperation,
        KeyError,
        UnicodeDecodeError
    ):

        db.session.rollback()

        flash("Import failed. Please check your CSV data and format.")

    except Exception:

        db.session.rollback()

        flash("Something went wrong while importing products.")

    return redirect(url_for("main.products"))
