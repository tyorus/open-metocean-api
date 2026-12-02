"""Sea-level observation endpoints (local storage backed)."""

from __future__ import annotations

from datetime import datetime

from fastapi import APIRouter, Depends, Query

from open_metocean_api.api.deps import get_observation_service
from open_metocean_api.application.observations import ObservationService
from open_metocean_api.schemas.observations import (
    ObservationPointResponse,
    ObservationSeriesResponse,
)

router = APIRouter(tags=["sea-level"])


@router.get("/sea-level/observations", response_model=ObservationSeriesResponse)
def get_sea_level_observations(
    station_id: str = Query(..., description="Canonical station id, e.g. uhslc-161"),
    start: datetime = Query(..., description="Inclusive UTC start (ISO-8601)"),
    end: datetime = Query(..., description="Inclusive UTC end (ISO-8601)"),
    service: ObservationService = Depends(get_observation_service),
) -> ObservationSeriesResponse:
    """Return locally stored UHSLC observations for an allow-listed station.

    This endpoint does **not** call UHSLC over the network. Acquire data first via
    the ``open-metocean`` CLI.
    """
    series = service.get_observations(station_id, start=start, end=end)
    return ObservationSeriesResponse(
        station_id=station_id,
        product_kind=series.product_kind,
        variable=series.variable.code,
        unit=series.variable.unit,
        latitude=series.location.latitude,
        longitude=series.location.longitude,
        horizontal_datum=series.location.horizontal_datum,
        reference_datum=series.vertical_reference,
        points=[
            ObservationPointResponse(time=p.time, value=p.value, quality=p.quality)
            for p in series.points
        ],
        provider_id=series.provenance.provider_id,
        dataset_id=series.provenance.dataset_id,
        native_variable=series.provenance.native_variable,
        source_url=series.provenance.source_url,
        attribution=series.provenance.attribution,
        retrieved_at=series.provenance.retrieved_at,
        license_name=series.provenance.license_name,
        license_url=series.provenance.license_url,
        license_summary=series.provenance.license_summary,
        warnings=series.warnings,
    )
