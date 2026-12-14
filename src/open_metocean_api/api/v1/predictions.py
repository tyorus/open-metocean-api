"""Harmonic tide prediction endpoints (local EOT20)."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from fastapi import APIRouter, Depends, Query

from open_metocean_api.api.deps import get_catalog, get_settings_from_app
from open_metocean_api.application.predictions import PredictionService
from open_metocean_api.config import Settings
from open_metocean_api.infrastructure.catalog import CatalogRepository
from open_metocean_api.schemas.predictions import (
    ConstituentAmplitudeResponse,
    PredictionPointResponse,
    TidePredictionResponse,
)

router = APIRouter(tags=["tides"])


def _prediction_service(
    settings: Settings,
    catalog: CatalogRepository,
) -> PredictionService:
    return PredictionService(
        catalog=catalog,
        eot20_dir=Path(settings.eot20_dir),
    )


@router.get("/tides/predictions", response_model=TidePredictionResponse)
def get_tide_predictions(
    lat: float = Query(..., description="Requested WGS84 latitude"),
    lon: float = Query(..., description="Requested WGS84 longitude"),
    start: datetime = Query(..., description="Inclusive UTC start (ISO-8601)"),
    end: datetime = Query(..., description="Inclusive UTC end (ISO-8601)"),
    interval_hours: float = Query(1.0, description="Output interval in hours"),
    settings: Settings = Depends(get_settings_from_app),
    catalog: CatalogRepository = Depends(get_catalog),
) -> TidePredictionResponse:
    """Return EOT20 harmonic predictions from the **local** model directory.

    Does not download EOT20 on request.
    """
    service = _prediction_service(settings, catalog)
    series, meta = service.predict(
        latitude=lat,
        longitude=lon,
        start=start,
        end=end,
        interval_hours=interval_hours,
    )
    return TidePredictionResponse(
        product_kind=series.product_kind,
        variable=series.variable.code,
        unit=series.variable.unit,
        requested_latitude=meta["requested_latitude"],
        requested_longitude=meta["requested_longitude"],
        selected_latitude=meta["selected_latitude"],
        selected_longitude=meta["selected_longitude"],
        horizontal_datum=series.location.horizontal_datum,
        extraction_method=meta["extraction_method"],
        distance_km=meta["distance_km"],
        reference_datum=series.vertical_reference,
        points=[PredictionPointResponse(time=p.time, value=p.value) for p in series.points],
        constituents=[
            ConstituentAmplitudeResponse(
                name=c["name"], amplitude_m=c["amplitude_m"], phase_deg=c["phase_deg"]
            )
            for c in meta["constituents"]
        ],
        provider_id=series.provenance.provider_id,
        dataset_id=series.provenance.dataset_id,
        model_id=series.provenance.model_id,
        model_version=series.provenance.model_version,
        doi=meta.get("doi"),
        source_url=series.provenance.source_url,
        attribution=series.provenance.attribution,
        retrieved_at=series.provenance.retrieved_at,
        license_name=series.provenance.license_name,
        license_url=series.provenance.license_url,
        license_summary=series.provenance.license_summary,
        synthesis=meta.get("synthesis"),
        warnings=series.warnings,
    )
