"""Location discovery endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query

from open_metocean_api.api.deps import get_catalog
from open_metocean_api.application.stations import StationService
from open_metocean_api.infrastructure.catalog import CatalogRepository
from open_metocean_api.schemas.locations import NearestStationResponse
from open_metocean_api.schemas.stations import StationResponse

router = APIRouter(tags=["locations"])


@router.get("/locations/nearest-station", response_model=NearestStationResponse)
def nearest_station(
    latitude: float = Query(..., description="Requested WGS84 latitude"),
    longitude: float = Query(..., description="Requested WGS84 longitude"),
    max_distance_km: float | None = Query(
        None,
        description="Optional maximum distance in kilometres",
    ),
    catalog: CatalogRepository = Depends(get_catalog),
) -> NearestStationResponse:
    """Return the nearest curated station (catalog preferred, else allow-list)."""
    result = StationService(catalog).nearest_station(
        latitude=latitude,
        longitude=longitude,
        max_distance_km=max_distance_km,
    )
    station = result.station
    return NearestStationResponse(
        station=StationResponse(
            station_id=station.station_id,
            provider_id=station.provider_id,
            provider_station_code=station.provider_station_code,
            name=station.name,
            country=station.country,
            latitude=station.latitude,
            longitude=station.longitude,
            horizontal_datum=station.horizontal_datum,
            reference_datum=station.reference_datum,
            gloss_id=station.gloss_id,
            notes=station.notes,
        ),
        distance_km=result.distance_km,
        requested_latitude=result.requested_latitude,
        requested_longitude=result.requested_longitude,
    )
