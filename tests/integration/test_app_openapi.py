"""Application initialization and OpenAPI smoke tests."""

from fastapi.testclient import TestClient

from open_metocean_api import __version__
from open_metocean_api.main import create_app


def test_create_app_sets_metadata() -> None:
    app = create_app()
    assert app.title == "Open Metocean API"
    assert app.version == __version__


def test_openapi_schema_includes_r2a_paths(client: TestClient) -> None:
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    paths = schema["paths"]
    assert "/health" in paths
    assert "/api/v1/health" in paths
    assert "/api/v1/stations" in paths
    assert "/api/v1/stations/{station_id}" in paths
    assert "/api/v1/sea-level/observations" in paths
    assert "/api/v1/tides/predictions" in paths
