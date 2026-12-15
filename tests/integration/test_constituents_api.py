"""API contract tests for local EOT20 constituent inventory."""

from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

from open_metocean_api.config import Settings
from open_metocean_api.main import create_app

FIXTURE_ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "eot20"


def test_constituents_list_from_fixture(tmp_data_dir: Path) -> None:
    settings = Settings(
        app_env="test",
        data_dir=tmp_data_dir,
        catalog_dir=tmp_data_dir / "catalog",
        eot20_dir=FIXTURE_ROOT,
    )
    app = create_app(settings)
    with TestClient(app) as client:
        response = client.get("/api/v1/tides/constituents")
        assert response.status_code == 200
        body = response.json()
        assert body["provider_id"] == "eot20"
        assert body["dataset_id"] == "eot20-ocean-tides"
        assert body["count_available"] == 17
        assert all(c["available"] for c in body["constituents"])
        assert body["amplitude_native_unit"] == "cm"
        assert body["phase_unit"] == "degrees"


def test_constituents_model_missing(tmp_data_dir: Path) -> None:
    settings = Settings(
        app_env="test",
        data_dir=tmp_data_dir,
        catalog_dir=tmp_data_dir / "catalog",
        eot20_dir=tmp_data_dir / "missing-eot20",
    )
    app = create_app(settings)
    with TestClient(app) as client:
        response = client.get("/api/v1/tides/constituents")
        assert response.status_code == 503
        assert response.json()["error"]["code"] == "model_unavailable"
