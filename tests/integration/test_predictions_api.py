"""API contract tests for EOT20 harmonic predictions (fixture-backed)."""

from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from open_metocean_api.config import Settings
from open_metocean_api.main import create_app

FIXTURE_ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "eot20"


def test_predictions_api_fixture(tmp_path: Path, tmp_data_dir: Path) -> None:
    db_path = tmp_path / "catalog.sqlite"
    settings = Settings(
        app_name="Open Metocean API Test",
        app_env="test",
        log_level="WARNING",
        database_url=f"sqlite+pysqlite:///{db_path.as_posix()}",
        data_dir=tmp_data_dir,
        eot20_dir=FIXTURE_ROOT,
    )
    app = create_app(settings)
    with TestClient(app) as client:
        response = client.get(
            "/api/v1/tides/predictions",
            params={
                "lat": 1.13,
                "lon": 103.9,
                "start": "2020-01-01T00:00:00Z",
                "end": "2020-01-01T03:00:00Z",
            },
        )
        assert response.status_code == 200
        body = response.json()
        assert body["product_kind"] == "harmonic_prediction"
        assert body["variable"] == "tidal_elevation"
        assert body["unit"] == "m"
        assert body["provider_id"] == "eot20"
        assert body["doi"] == "10.17882/79489"
        assert body["license_name"]
        assert body["attribution"]
        assert body["extraction_method"] == "nearest_valid_wet_grid_cell"
        assert (
            "chart datum" in (body["reference_datum"] or "").lower()
            or "model" in (body["reference_datum"] or "").lower()
        )
        assert len(body["points"]) == 4
        assert len(body["constituents"]) == 17
        assert any("navigation" in w.lower() for w in body["warnings"])
        assert any("observation" in w.lower() for w in body["warnings"])


def test_predictions_product_kind_not_observation(tmp_path: Path, tmp_data_dir: Path) -> None:
    db_path = tmp_path / "catalog.sqlite"
    settings = Settings(
        app_env="test",
        database_url=f"sqlite+pysqlite:///{db_path.as_posix()}",
        data_dir=tmp_data_dir,
        eot20_dir=FIXTURE_ROOT,
    )
    app = create_app(settings)
    with TestClient(app) as client:
        body = client.get(
            "/api/v1/tides/predictions",
            params={
                "lat": 1.13,
                "lon": 103.9,
                "start": "2020-01-01T00:00:00Z",
                "end": "2020-01-01T01:00:00Z",
            },
        ).json()
        assert body["product_kind"] != "observation"
        assert body["variable"] != "water_level_observed"


def test_predictions_invalid_range(tmp_path: Path, tmp_data_dir: Path) -> None:
    db_path = tmp_path / "catalog.sqlite"
    settings = Settings(
        app_env="test",
        database_url=f"sqlite+pysqlite:///{db_path.as_posix()}",
        data_dir=tmp_data_dir,
        eot20_dir=FIXTURE_ROOT,
    )
    app = create_app(settings)
    with TestClient(app) as client:
        response = client.get(
            "/api/v1/tides/predictions",
            params={
                "lat": 1.13,
                "lon": 103.9,
                "start": "2020-01-02T00:00:00Z",
                "end": "2020-01-01T00:00:00Z",
            },
        )
        assert response.status_code == 400
        assert response.json()["error"]["code"] == "invalid_time_range"
