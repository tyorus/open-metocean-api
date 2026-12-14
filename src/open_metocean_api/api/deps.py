"""FastAPI dependency providers."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import Request

from open_metocean_api.application.observations import ObservationService
from open_metocean_api.config import Settings
from open_metocean_api.infrastructure.catalog import CatalogRepository


@lru_cache
def _catalog_for(catalog_dir: str) -> CatalogRepository:
    return CatalogRepository(Path(catalog_dir))


def get_settings_from_app(request: Request) -> Settings:
    return request.app.state.settings  # type: ignore[no-any-return]


def get_catalog(request: Request) -> CatalogRepository:
    settings: Settings = request.app.state.settings
    return _catalog_for(str(settings.resolved_catalog_dir().resolve()))


def get_observation_service(request: Request) -> ObservationService:
    settings: Settings = request.app.state.settings
    catalog = _catalog_for(str(settings.resolved_catalog_dir().resolve()))
    return ObservationService(catalog=catalog, data_root=Path(settings.data_dir))
