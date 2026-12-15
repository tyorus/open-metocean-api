"""API contract tests for nearest-station discovery."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_nearest_station_jakarta(client: TestClient) -> None:
    response = client.get(
        "/api/v1/locations/nearest-station",
        params={"latitude": -6.12, "longitude": 106.85},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["station"]["station_id"] == "uhslc-161"
    assert body["distance_km"] < 5.0


def test_nearest_station_max_distance_none(client: TestClient) -> None:
    response = client.get(
        "/api/v1/locations/nearest-station",
        params={"latitude": -6.12, "longitude": 106.85, "max_distance_km": 0.001},
    )
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "station_not_found"


def test_nearest_station_invalid_coords(client: TestClient) -> None:
    response = client.get(
        "/api/v1/locations/nearest-station",
        params={"latitude": 100.0, "longitude": 106.85},
    )
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "invalid_coordinates"
