import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


def _database_url():
    url = os.getenv("DATABASE_URL", "").strip()
    if not url:
        return "sqlite:///" + os.path.join(BASE_DIR, "job_integrity.db")
    # Render gives "postgres://", but SQLAlchemy 2 needs "postgresql://"
    if url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    return url


class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "job-integrity-dev-secret-key"
    )

    SQLALCHEMY_DATABASE_URI = _database_url()

    # Reconnect cleanly if Render's database drops idle connections
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 280}

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv("RENDER") is not None  # True on Render (HTTPS)
    SESSION_PERMANENT = False

    # AI Assistant
    AI_API_KEY = os.getenv(
        "AI_API_KEY",
        ""
    )

    AI_MODEL = os.getenv(
        "AI_MODEL",
        "gpt-4o-mini"
    )