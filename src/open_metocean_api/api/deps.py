"""FastAPI dependency providers."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from fastapi import Request
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from open_metocean_api.application.observations import ObservationService
from open_metocean_api.config import Settings
from open_metocean_api.infrastructure.db.session import get_engine, get_session_factory, init_db


@lru_cache
def _engine_for(database_url: str) -> Engine:
    engine = get_engine(database_url)
    init_db(engine)
    return engine


@lru_cache
def _session_factory_for(database_url: str) -> sessionmaker[Session]:
    return get_session_factory(_engine_for(database_url))


def get_settings_from_app(request: Request) -> Settings:
    return request.app.state.settings  # type: ignore[no-any-return]


def get_observation_service(request: Request) -> ObservationService:
    settings: Settings = request.app.state.settings
    factory = _session_factory_for(settings.database_url)
    return ObservationService(session_factory=factory, data_root=Path(settings.data_dir))
