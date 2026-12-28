import logging
import secrets

from pydantic import Field
from pydantic_settings import BaseSettings


def random_secret() -> str:
    return secrets.token_hex(32)


class Settings(BaseSettings):
    APP_NAME: str = "CLIuno FastAPI Template"
    # Absolute base for uploaded image URLs; falls back to the request origin when unset
    PUBLIC_BASE_URL: str = ""
    DATABASE_URL: str = "sqlite:///./app.db"
    # Random per process when unset: tokens then stop working on restart and are not
    # shared between workers, so set both in production.
    SECRET_KEY: str = Field(default_factory=random_secret)
    REFRESH_SECRET_KEY: str = Field(default_factory=random_secret)
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    CORS_ORIGINS: list[str] = ["*"]

    model_config = {"env_file": ".env", "extra": "ignore", "env_ignore_empty": True}


settings = Settings()

for _name in ("SECRET_KEY", "REFRESH_SECRET_KEY"):
    if _name not in settings.model_fields_set:
        logging.getLogger("uvicorn.error").warning(
            "%s is not set; using a random one until restart", _name
        )
