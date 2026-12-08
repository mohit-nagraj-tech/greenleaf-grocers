
from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash
from getpass import getpass

app = create_app()

with app.app_context():

    existing_user = User.query.filter_by(
        username="admin"
    ).first()

    if existing_user:
        print("Admin account already exists.")

    else:
        print("Create your GreenLeaf Grocers admin account")

        password = getpass("Enter admin password: ")
        confirm_password = getpass("Confirm admin password: ")

        if not password:
            print("Password cannot be empty.")

        elif password != confirm_password:
            print("Passwords do not match.")

        elif len(password) < 8:
            print("Password must contain at least 8 characters.")

        else:
            admin = User(
                username="admin",
                password_hash=generate_password_hash(password),
                role="Admin"
            )

            db.session.add(admin)
            db.session.commit()

            print("Admin account created successfully!")
