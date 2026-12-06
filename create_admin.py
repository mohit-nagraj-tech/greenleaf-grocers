from app import create_app, db
from app.models import User
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():

    existing_user = User.query.filter_by(
        username="admin"
    ).first()

    if existing_user:
        print("Admin account already exists.")

    else:
        admin = User(
            username="admin",
            password_hash=generate_password_hash("Admin@123"),
            role="Admin"
        )

        db.session.add(admin)
        db.session.commit()

        print("Admin account created successfully!")