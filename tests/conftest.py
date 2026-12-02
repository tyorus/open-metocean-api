"""Shared pytest fixtures."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session, sessionmaker

from open_metocean_api.application.observations import ObservationService
from open_metocean_api.config import Settings
from open_metocean_api.infrastructure.db.session import get_engine, get_session_factory, init_db
from open_metocean_api.main import create_app

FIXTURES_DIR = Path(__file__).parent / "fixtures"
UHSLC_JAKARTA_FIXTURE = FIXTURES_DIR / "uhslc" / "jakarta_rq_sample.json"


@pytest.fixture
def tmp_data_dir(tmp_path: Path) -> Path:
    root = tmp_path / "data"
    root.mkdir()
    return root


@pytest.fixture
def settings(tmp_data_dir: Path, tmp_path: Path) -> Settings:
    db_path = tmp_path / "catalog.sqlite"
    return Settings(
        app_name="Open Metocean API Test",
        app_env="test",
        log_level="WARNING",
        database_url=f"sqlite+pysqlite:///{db_path.as_posix()}",
        data_dir=tmp_data_dir,
    )


@pytest.fixture
def session_factory(settings: Settings) -> sessionmaker[Session]:
    engine = get_engine(settings.database_url)
    init_db(engine)
    return get_session_factory(engine)


@pytest.fixture
def observation_service(
    settings: Settings,
    session_factory: sessionmaker[Session],
) -> ObservationService:
    return ObservationService(
        session_factory=session_factory,
        data_root=Path(settings.data_dir),
    )


@pytest.fixture
def client(settings: Settings) -> Iterator[TestClient]:
    app = create_app(settings)
    with TestClient(app) as test_client:
        yield test_client
