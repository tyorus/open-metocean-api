"""EOT20 harmonic prediction use-case (local dataset only)."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path

from sqlalchemy.orm import Session, sessionmaker

from open_metocean_api.adapters.eot20.constants import (
    EOT20_ATTRIBUTION,
    EOT20_DATASET_ID,
    EOT20_DOI,
    EOT20_LICENSE_NAME,
    EOT20_LICENSE_URL,
    EOT20_MODEL_VERSION,
    EOT20_PROVIDER_ID,
    EOT20_SOURCE_URL,
    EOT20_VERTICAL_REFERENCE,
    EOT20_WARNINGS,
)
from open_metocean_api.adapters.eot20.extract import extract_nearest_wet_cell
from open_metocean_api.adapters.eot20.grid import resolve_ocean_tides_dir
from open_metocean_api.adapters.eot20.synthesize import synthesize_elevation_metres
from open_metocean_api.core.exceptions import AppError
from open_metocean_api.domain.models.metocean import (
    Coordinates,
    DataPoint,
    Provenance,
    TimeSeries,
    VariableQuantity,
)
from open_metocean_api.infrastructure.db.repository import CatalogRepository


class PredictionService:
    """Synthesize harmonic tide predictions from a local EOT20 ocean_tides tree."""

    def __init__(
        self,
        *,
        session_factory: sessionmaker[Session],
        eot20_dir: Path,
        max_points: int = 24 * 14,
    ) -> None:
        self._session_factory = session_factory
        self._eot20_dir = eot20_dir
        self._max_points = max_points

    def _ocean_dir(self) -> Path:
        try:
            return resolve_ocean_tides_dir(self._eot20_dir)
        except FileNotFoundError as exc:
            raise AppError(
                "model_unavailable",
                (
                    "Local EOT20 ocean_tides dataset not found. "
                    "Run open-metocean prepare-eot20 (or point EOT20_DIR at a fixture)."
                ),
                status_code=503,
                details={"eot20_dir": str(self._eot20_dir)},
            ) from exc

    def predict(
        self,
        *,
        latitude: float,
        longitude: float,
        start: datetime,
        end: datetime,
        interval_hours: float = 1.0,
    ) -> tuple[TimeSeries, dict]:
        start_utc = _require_utc(start, "start")
        end_utc = _require_utc(end, "end")
        if end_utc <= start_utc:
            raise AppError("invalid_time_range", "end must be after start", status_code=400)
        if interval_hours <= 0:
            raise AppError("invalid_interval", "interval_hours must be positive", status_code=400)

        times: list[datetime] = []
        cursor = start_utc
        while cursor <= end_utc:
            times.append(cursor)
            cursor = cursor + timedelta(hours=interval_hours)
            if len(times) > self._max_points:
                raise AppError(
                    "window_too_large",
                    f"Request exceeds max {self._max_points} prediction points",
                    status_code=400,
                )

        ocean_dir = self._ocean_dir()
        extraction = extract_nearest_wet_cell(ocean_dir, latitude, longitude)
        values = synthesize_elevation_metres(extraction, times)

        points = [
            DataPoint(time=t, value=v, quality="unknown")
            for t, v in zip(times, values, strict=True)
        ]
        series = TimeSeries(
            location=Coordinates(latitude=latitude, longitude=longitude),
            variable=VariableQuantity(
                code="tidal_elevation",
                unit="m",
                description="Astronomical/harmonic tidal elevation from EOT20 constituents",
            ),
            product_kind="harmonic_prediction",
            vertical_reference=EOT20_VERTICAL_REFERENCE,
            points=points,
            provenance=Provenance(
                provider_id=EOT20_PROVIDER_ID,
                dataset_id=EOT20_DATASET_ID,
                model_id=EOT20_MODEL_VERSION,
                model_version=EOT20_MODEL_VERSION,
                native_variable="amplitude/phase constituents",
                source_url=EOT20_SOURCE_URL,
                attribution=EOT20_ATTRIBUTION,
                retrieved_at=datetime.now(UTC),
                license_name=EOT20_LICENSE_NAME,
                license_url=EOT20_LICENSE_URL,
                license_summary=(
                    "CC BY 4.0 (DataCite rightsList for DOI 10.17882/79489; "
                    "SEANOE JSON-LD license URL). Attribution required."
                ),
                is_synthetic=False,
            ),
            warnings=list(EOT20_WARNINGS),
        )
        meta = {
            "requested_latitude": extraction.requested_latitude,
            "requested_longitude": extraction.requested_longitude,
            "selected_latitude": extraction.selected_latitude,
            "selected_longitude": extraction.selected_longitude,
            "distance_km": extraction.distance_km,
            "extraction_method": extraction.method,
            "constituents": [
                {
                    "name": c.name,
                    "amplitude_m": c.amplitude_m,
                    "phase_deg": c.phase_deg,
                }
                for c in extraction.constituents
            ],
            "doi": EOT20_DOI,
            "model_version": EOT20_MODEL_VERSION,
            "synthesis": "pyTMD.predict.time_series corrections=FES",
        }

        # Best-effort catalog touch (does not change R2-A observation tables semantics).
        with self._session_factory() as session:
            repo = CatalogRepository(session)
            repo.upsert_eot20_dataset(
                storage_path=str(ocean_dir),
                metadata=meta,
            )
            session.commit()
        return series, meta


def _require_utc(value: datetime, name: str) -> datetime:
    if value.tzinfo is None:
        raise AppError(
            "invalid_time",
            f"{name} must be timezone-aware UTC (ISO-8601 with offset or Z)",
            status_code=400,
        )
    return value.astimezone(UTC)
