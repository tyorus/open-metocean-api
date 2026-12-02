"""Application configuration loaded from environment variables."""

from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for local development and tests.

    No paid services or cloud credentials are required. PostgreSQL may run locally;
    SQLite is allowed for automated tests only.
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )

    app_name: str = Field(default="Open Metocean API", validation_alias="APP_NAME")
    app_env: str = Field(default="local", validation_alias="APP_ENV")
    log_level: str = Field(default="INFO", validation_alias="LOG_LEVEL")
    database_url: str = Field(
        default="postgresql+psycopg://open_metocean:open_metocean@127.0.0.1:5432/open_metocean",
        validation_alias="DATABASE_URL",
        description="SQLAlchemy URL. Prefer PostgreSQL locally; SQLite for tests only.",
    )
    data_dir: Path = Field(
        default=Path("data"),
        validation_alias="DATA_DIR",
        description="Local filesystem root for acquired scientific data (Parquet, etc.).",
    )
    eot20_dir: Path = Field(
        default=Path("data/eot20/sea"),
        validation_alias="EOT20_DIR",
        description=("Local EOT20 model root containing ocean_tides/*.nc (SEA subset or fixture)."),
    )


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()
