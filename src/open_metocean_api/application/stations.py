"""Station discovery use-cases (catalog + allow-list)."""

from __future__ import annotations

from dataclasses import dataclass

from open_metocean_api.adapters.uhslc.stations import list_allowed_stations
from open_metocean_api.application.geo import haversine_km
from open_metocean_api.core.exceptions import AppError
from open_metocean_api.infrastructure.catalog import CatalogRepository, StationRecord


@dataclass(frozen=True, slots=True)
class StationCandidate:
    station_id: str
    provider_id: str
    provider_station_code: str
    name: str
    country: str
    latitude: float
    longitude: float
    horizontal_datum: str = "WGS84"
    reference_datum: str | None = None
    gloss_id: int | None = None
    notes: str | None = None


@dataclass(frozen=True, slots=True)
class NearestStationResult:
    station: StationCandidate
    distance_km: float
    requested_latitude: float
    requested_longitude: float


class StationService:
    """Resolve stations from the Parquet catalog with allow-list fallback."""

    def __init__(self, catalog: CatalogRepository) -> None:
        self._catalog = catalog

    def list_candidates(self) -> list[StationCandidate]:
        records = self._catalog.list_stations()
        if records:
            return [_from_record(row) for row in records]
        return [
            StationCandidate(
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

    def nearest_station(
        self,
        *,
        latitude: float,
        longitude: float,
        max_distance_km: float | None = None,
    ) -> NearestStationResult:
        if not (-90.0 <= latitude <= 90.0) or not (-180.0 <= longitude <= 180.0):
            raise AppError(
                "invalid_coordinates",
                "latitude must be in [-90, 90] and longitude in [-180, 180]",
                status_code=400,
            )
        if max_distance_km is not None and max_distance_km <= 0:
            raise AppError(
                "invalid_max_distance",
                "max_distance_km must be positive when provided",
                status_code=400,
            )

        best: NearestStationResult | None = None
        for candidate in self.list_candidates():
            distance = haversine_km(
                latitude,
                longitude,
                candidate.latitude,
                candidate.longitude,
            )
            if max_distance_km is not None and distance > max_distance_km:
                continue
            if best is None or distance < best.distance_km:
                best = NearestStationResult(
                    station=candidate,
                    distance_km=distance,
                    requested_latitude=latitude,
                    requested_longitude=longitude,
                )

        if best is None:
            raise AppError(
                "station_not_found",
                "No station found within the requested distance",
                status_code=404,
                details={
                    "latitude": latitude,
                    "longitude": longitude,
                    "max_distance_km": max_distance_km,
                },
            )
        return best


def _from_record(row: StationRecord) -> StationCandidate:
    return StationCandidate(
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
