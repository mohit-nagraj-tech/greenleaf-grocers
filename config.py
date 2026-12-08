
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Use an environment variable for the secret key.
    # The fallback is only for local development.
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "dev-only-change-before-deployment"
    )

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + os.path.join(BASE_DIR, "greenleaf.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
