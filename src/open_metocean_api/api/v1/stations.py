"""Station catalog endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends

from open_metocean_api.adapters.uhslc.stations import get_allowed_station, list_allowed_stations
from open_metocean_api.api.deps import _session_factory_for, get_settings_from_app
from open_metocean_api.config import Settings
from open_metocean_api.core.exceptions import AppError
from open_metocean_api.infrastructure.db.repository import CatalogRepository
from open_metocean_api.infrastructure.db.session import session_scope
from open_metocean_api.schemas.stations import StationListResponse, StationResponse

router = APIRouter(tags=["stations"])


def _from_allow_list(station_id: str) -> StationResponse | None:
    spec = get_allowed_station(station_id)
    if spec is None:
        return None
    return StationResponse(
        station_id=spec.station_id,
        provider_id="uhslc",
        provider_station_code=str(spec.uhslc_id),
        name=spec.name,
        country=spec.country,
        latitude=spec.latitude,
        longitude=spec.longitude,
        gloss_id=spec.gloss_id,
        notes=spec.notes,
    )


@router.get("/stations", response_model=StationListResponse)
def list_stations(
    settings: Settings = Depends(get_settings_from_app),
) -> StationListResponse:
    """List R2-A allow-listed stations (catalog values preferred when present)."""
    factory = _session_factory_for(settings.database_url)
    with session_scope(factory) as session:
        repo = CatalogRepository(session)
        records = repo.list_stations()
        if records:
            stations = [
                StationResponse(
                    station_id=row.station_id,
                    provider_id=row.provider_id,
                    provider_station_code=row.provider_station_code,
                    name=row.name,
                    country=row.country,
                    latitude=row.latitude,
                    longitude=row.longitude,
                    horizontal_datum=row.horizontal_datum,
                    reference_datum=row.reference_datum,
                    gloss_id=row.gloss_id,
                    notes=row.notes,
                )
                for row in records
            ]
            return StationListResponse(stations=stations, count=len(stations))

    stations = [
        StationResponse(
            station_id=spec.station_id,
            provider_id="uhslc",
            provider_station_code=str(spec.uhslc_id),
            name=spec.name,
            country=spec.country,
            latitude=spec.latitude,
            longitude=spec.longitude,
            gloss_id=spec.gloss_id,
            notes=spec.notes,
        )
        for spec in list_allowed_stations()
    ]
    return StationListResponse(stations=stations, count=len(stations))


@router.get("/stations/{station_id}", response_model=StationResponse)
def get_station(
    station_id: str,
    settings: Settings = Depends(get_settings_from_app),
) -> StationResponse:
    factory = _session_factory_for(settings.database_url)
    with session_scope(factory) as session:
        repo = CatalogRepository(session)
        row = repo.get_station(station_id)
        if row is not None:
            return StationResponse(
                station_id=row.station_id,
                provider_id=row.provider_id,
                provider_station_code=row.provider_station_code,
                name=row.name,
                country=row.country,
                latitude=row.latitude,
                longitude=row.longitude,
                horizontal_datum=row.horizontal_datum,
                reference_datum=row.reference_datum,
                gloss_id=row.gloss_id,
                notes=row.notes,
            )

    fallback = _from_allow_list(station_id)
    if fallback is None:
        raise AppError("station_not_found", f"Unknown station_id '{station_id}'", status_code=404)
    return fallback
