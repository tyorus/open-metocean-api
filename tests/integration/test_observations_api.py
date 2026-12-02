"""API contract tests for stations and local observations (fixture-backed)."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session, sessionmaker

from open_metocean_api.application.observations import ObservationService
from open_metocean_api.config import Settings

FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "uhslc" / "jakarta_rq_sample.json"


def test_list_stations_returns_allow_list(client: TestClient) -> None:
    response = client.get("/api/v1/stations")
    assert response.status_code == 200
    body = response.json()
    assert body["count"] >= 6
    ids = {s["station_id"] for s in body["stations"]}
    assert "uhslc-161" in ids
    assert "uhslc-327" in ids


def test_get_station_unknown(client: TestClient) -> None:
    response = client.get("/api/v1/stations/uhslc-99999")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "station_not_found"


def test_observations_require_local_data(client: TestClient) -> None:
    response = client.get(
        "/api/v1/sea-level/observations",
        params={
            "station_id": "uhslc-161",
            "start": "2020-01-01T00:00:00Z",
            "end": "2020-01-01T05:00:00Z",
        },
    )
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "data_unavailable"


def test_observations_end_to_end_from_fixture(
    client: TestClient,
    settings: Settings,
    session_factory: sessionmaker[Session],
) -> None:
    service = ObservationService(
        session_factory=session_factory,
        data_root=Path(settings.data_dir),
    )
    service.seed_allow_listed_stations()
    service.acquire_station_window(
        "uhslc-161",
        start=datetime(2020, 1, 1, tzinfo=UTC),
        end=datetime(2020, 1, 1, 5, tzinfo=UTC),
        fixture_path=FIXTURE,
    )

    response = client.get(
        "/api/v1/sea-level/observations",
        params={
            "station_id": "uhslc-161",
            "start": "2020-01-01T00:00:00Z",
            "end": "2020-01-01T05:00:00Z",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["product_kind"] == "observation"
    assert body["variable"] == "water_level_observed"
    assert body["unit"] == "m"
    assert body["provider_id"] == "uhslc"
    assert body["dataset_id"] == "global_hourly_rqds"
    assert body["reference_datum"] == "station datum"
    assert body["license_summary"]
    assert body["attribution"]
    assert any("legal use" in w.lower() for w in body["warnings"])
    assert len(body["points"]) == 5
    assert body["points"][0]["value"] == 1.456
    assert body["points"][2]["value"] is None


def test_invalid_time_range(client: TestClient) -> None:
    response = client.get(
        "/api/v1/sea-level/observations",
        params={
            "station_id": "uhslc-161",
            "start": "2020-01-02T00:00:00Z",
            "end": "2020-01-01T00:00:00Z",
        },
    )
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "invalid_time_range"
