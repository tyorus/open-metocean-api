"""Application configuration loaded from environment variables."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for local development and tests.

    No paid services or cloud credentials are required. Catalog metadata lives as
    Parquet files under DATA_DIR/catalog (or CATALOG_DIR).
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
    data_dir: Path = Field(
        default=Path("data"),
        validation_alias="DATA_DIR",
        description="Local filesystem root for acquired scientific data (Parquet, etc.).",
    )
    catalog_dir: Path | None = Field(
        default=None,
        validation_alias="CATALOG_DIR",
        description="Parquet catalog directory; defaults to DATA_DIR/catalog.",
    )
    eot20_dir: Path = Field(
        default=Path("data/eot20/sea"),
        validation_alias="EOT20_DIR",
        description=("Local EOT20 model root containing ocean_tides/*.nc (SEA subset or fixture)."),
    )

    @field_validator("data_dir", "eot20_dir", mode="before")
    @classmethod
    def _as_path(cls, value: object) -> object:
        if isinstance(value, str):
            return Path(value)
        return value

    @field_validator("catalog_dir", mode="before")
    @classmethod
    def _optional_path(cls, value: object) -> object:
        if value is None or value == "":
            return None
        if isinstance(value, str):
            return Path(value)
        return value

    @model_validator(mode="after")
    def _default_catalog_dir(self) -> Settings:
        if self.catalog_dir is None:
            self.catalog_dir = Path(self.data_dir) / "catalog"
        return self

    def resolved_catalog_dir(self) -> Path:
        """Return the catalog directory (never None after validation)."""
        assert self.catalog_dir is not None
        return Path(self.catalog_dir)


@lru_cache
def get_settings() -> Settings:
    """Return cached settings instance."""
    return Settings()
