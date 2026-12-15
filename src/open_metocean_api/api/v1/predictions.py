"""Harmonic tide prediction endpoints (local EOT20)."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from fastapi import APIRouter, Depends, Query

from open_metocean_api.adapters.eot20.constants import (
    EOT20_CONSTITUENTS,
    EOT20_DATASET_ID,
    EOT20_DOI,
    EOT20_LICENSE_NAME,
    EOT20_LICENSE_URL,
    EOT20_MODEL_VERSION,
    EOT20_NATIVE_AMP_UNIT,
    EOT20_PHASE_UNIT,
    EOT20_PROVIDER_ID,
    EOT20_SOURCE_URL,
    EOT20_WARNINGS,
)
from open_metocean_api.adapters.eot20.grid import (
    list_available_constituents,
    resolve_ocean_tides_dir,
)
from open_metocean_api.api.deps import get_catalog, get_settings_from_app
from open_metocean_api.application.predictions import PredictionService
from open_metocean_api.config import Settings
from open_metocean_api.core.exceptions import AppError
from open_metocean_api.infrastructure.catalog import CatalogRepository
from open_metocean_api.schemas.constituents import ConstituentInfoResponse, TideConstituentsResponse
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


@router.get("/tides/constituents", response_model=TideConstituentsResponse)
def list_tide_constituents(
    settings: Settings = Depends(get_settings_from_app),
) -> TideConstituentsResponse:
    """List EOT20 ocean-tide constituents available in the local model directory."""
    try:
        ocean_dir = resolve_ocean_tides_dir(Path(settings.eot20_dir))
    except FileNotFoundError as exc:
        raise AppError(
            "model_unavailable",
            (
                "Local EOT20 ocean_tides dataset not found. "
                "Run open-metocean prepare-eot20 (or point EOT20_DIR at a fixture)."
            ),
            status_code=503,
            details={"eot20_dir": str(settings.eot20_dir)},
        ) from exc
    available = set(list_available_constituents(ocean_dir))
    constituents = [
        ConstituentInfoResponse(name=name, available=name in available)
        for name in EOT20_CONSTITUENTS
    ]
    return TideConstituentsResponse(
        provider_id=EOT20_PROVIDER_ID,
        dataset_id=EOT20_DATASET_ID,
        model_version=EOT20_MODEL_VERSION,
        doi=EOT20_DOI,
        source_url=EOT20_SOURCE_URL,
        license_name=EOT20_LICENSE_NAME,
        license_url=EOT20_LICENSE_URL,
        amplitude_native_unit=EOT20_NATIVE_AMP_UNIT,
        phase_unit=EOT20_PHASE_UNIT,
        constituents=constituents,
        count_available=len(available),
        warnings=list(EOT20_WARNINGS),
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
