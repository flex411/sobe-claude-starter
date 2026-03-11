"""Application settings loaded from environment variables."""

import os


class Settings:
    app_name: str = os.environ.get("APP_NAME", "My SOBE App")
    database_url: str = os.environ.get("DATABASE_URL", "")
    secret_key: str = os.environ.get("SECRET_KEY", "CHANGE-ME")
    log_level: str = os.environ.get("LOG_LEVEL", "INFO")


settings = Settings()
