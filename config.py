import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = "greenleaf-secret-key"

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + os.path.join(BASE_DIR, "greenleaf.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
