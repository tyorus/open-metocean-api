"""Shared pytest fixtures."""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from open_metocean_api.config import Settings
from open_metocean_api.main import create_app


@pytest.fixture
def settings() -> Settings:
    return Settings(app_name="Open Metocean API Test", app_env="test", log_level="WARNING")


@pytest.fixture
def client(settings: Settings) -> Iterator[TestClient]:
    app = create_app(settings)
    with TestClient(app) as test_client:
        yield test_client
