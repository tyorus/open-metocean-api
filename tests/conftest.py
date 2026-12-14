"""Shared pytest fixtures."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from open_metocean_api.application.observations import ObservationService
from open_metocean_api.config import Settings
from open_metocean_api.infrastructure.catalog import CatalogRepository
from open_metocean_api.main import create_app

FIXTURES_DIR = Path(__file__).parent / "fixtures"
UHSLC_JAKARTA_FIXTURE = FIXTURES_DIR / "uhslc" / "jakarta_rq_sample.json"


@pytest.fixture
def tmp_data_dir(tmp_path: Path) -> Path:
    root = tmp_path / "data"
    root.mkdir()
    return root


@pytest.fixture
def settings(tmp_data_dir: Path) -> Settings:
    return Settings(
        app_name="Open Metocean API Test",
        app_env="test",
        log_level="WARNING",
        data_dir=tmp_data_dir,
        catalog_dir=tmp_data_dir / "catalog",
    )


@pytest.fixture
def catalog(settings: Settings) -> CatalogRepository:
    return CatalogRepository(settings.resolved_catalog_dir())


@pytest.fixture
def observation_service(
    settings: Settings,
    catalog: CatalogRepository,
) -> ObservationService:
    return ObservationService(
        catalog=catalog,
        data_root=Path(settings.data_dir),
    )


@pytest.fixture
def client(settings: Settings) -> Iterator[TestClient]:
    app = create_app(settings)
    with TestClient(app) as test_client:
        yield test_client
