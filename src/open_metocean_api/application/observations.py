"""Observation acquisition and query use-cases."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

from sqlalchemy.orm import Session, sessionmaker

from open_metocean_api.adapters.uhslc.client import UhslcErddapClient, UhslcUpstreamError
from open_metocean_api.adapters.uhslc.mapping import (
    UHSLC_DATASET_ID,
    UHSLC_PROVIDER_ID,
    UHSLC_WARNINGS,
)
from open_metocean_api.adapters.uhslc.stations import (
    get_allowed_station,
    list_allowed_stations,
)
from open_metocean_api.core.exceptions import AppError
from open_metocean_api.domain.models.metocean import (
    Coordinates,
    Provenance,
    TimeSeries,
    VariableQuantity,
)
from open_metocean_api.infrastructure.db.repository import CatalogRepository
from open_metocean_api.infrastructure.storage.observations_parquet import ObservationParquetStore


class ObservationService:
    """Coordinate UHSLC acquisition, catalog updates, and local reads."""

    def __init__(
        self,
        *,
        session_factory: sessionmaker[Session],
        data_root: Path,
        client: UhslcErddapClient | None = None,
    ) -> None:
        self._session_factory = session_factory
        self._store = ObservationParquetStore(data_root / "observations")
        self._client = client or UhslcErddapClient()

    def seed_allow_listed_stations(self) -> int:
        """Ensure allow-listed stations and UHSLC dataset exist in the catalog."""
        with self._session_factory() as session:
            repo = CatalogRepository(session)
            repo.upsert_uhslc_dataset()
            for spec in list_allowed_stations():
                repo.upsert_station(spec)
            session.commit()
            return len(list_allowed_stations())

    def acquire_station_window(
        self,
        station_id: str,
        *,
        start: datetime,
        end: datetime,
        fixture_path: Path | None = None,
    ) -> TimeSeries:
        """Acquire (or load fixture), persist parquet, and record ingest metadata."""
        spec = get_allowed_station(station_id)
        if spec is None:
            raise AppError(
                "station_not_found",
                f"Station '{station_id}' is not in the R2-A allow-list",
                status_code=404,
            )
        start_utc = _require_utc(start, "start")
        end_utc = _require_utc(end, "end")
        if end_utc <= start_utc:
            raise AppError("invalid_time_range", "end must be after start", status_code=400)

        try:
            if fixture_path is not None:
                series = self._client.load_fixture(fixture_path, spec)
            else:
                series = self._client.fetch_observations(spec, start=start_utc, end=end_utc)
        except UhslcUpstreamError as exc:
            raise AppError(
                "upstream_error",
                exc.message,
                status_code=502,
                details=exc.details,
            ) from exc

        path, checksum = self._store.write_series(
            series,
            station_id=spec.station_id,
            dataset_id=UHSLC_DATASET_ID,
            window_start=start_utc,
            window_end=end_utc,
        )
        retrieved_at = series.provenance.retrieved_at or datetime.now(UTC)

        with self._session_factory() as session:
            repo = CatalogRepository(session)
            repo.upsert_uhslc_dataset()
            repo.upsert_station(spec, reference_datum=series.vertical_reference)
            repo.record_ingest_run(
                station_id=spec.station_id,
                dataset_id=UHSLC_DATASET_ID,
                provider_id=UHSLC_PROVIDER_ID,
                window_start=start_utc,
                window_end=end_utc,
                storage_path=str(path),
                point_count=len(series.points),
                retrieved_at=retrieved_at,
                checksum_sha256=checksum,
                provenance=series.provenance.model_dump(mode="json"),
            )
            session.commit()
        return series

    def get_observations(
        self,
        station_id: str,
        *,
        start: datetime,
        end: datetime,
    ) -> TimeSeries:
        """Serve observations from local storage overlapping the requested window."""
        spec = get_allowed_station(station_id)
        if spec is None:
            raise AppError(
                "station_not_found",
                f"Station '{station_id}' is not in the R2-A allow-list",
                status_code=404,
            )
        start_utc = _require_utc(start, "start")
        end_utc = _require_utc(end, "end")
        if end_utc <= start_utc:
            raise AppError("invalid_time_range", "end must be after start", status_code=400)

        with self._session_factory() as session:
            repo = CatalogRepository(session)
            station = repo.get_station(station_id)
            if station is None:
                # Allow-listed but not yet seeded/acquired.
                raise AppError(
                    "data_unavailable",
                    (
                        f"No catalog entry for '{station_id}'. "
                        "Run station seed/acquire before querying the API."
                    ),
                    status_code=404,
                )
            runs = repo.list_ingest_runs_for_station(station_id)
            overlapping = [
                run
                for run in runs
                if _as_utc(run.window_start) <= end_utc and _as_utc(run.window_end) >= start_utc
            ]
            if not overlapping:
                raise AppError(
                    "data_unavailable",
                    "No locally stored observations overlap the requested window",
                    status_code=404,
                    details={"station_id": station_id},
                )

            points = []
            provenance = None
            for run in overlapping:
                path = Path(run.storage_path)
                if not path.exists():
                    raise AppError(
                        "storage_missing",
                        f"Stored observation file missing: {path}",
                        status_code=500,
                    )
                points.extend(self._store.read_points(path))
                if run.provenance_json and provenance is None:
                    provenance = Provenance.model_validate(json.loads(run.provenance_json))

            filtered = [p for p in points if start_utc <= p.time <= end_utc]
            filtered.sort(key=lambda p: p.time)
            deduped = []
            seen: set[datetime] = set()
            for point in filtered:
                if point.time in seen:
                    continue
                seen.add(point.time)
                deduped.append(point)

            if provenance is None:
                raise AppError(
                    "data_unavailable",
                    "Ingest provenance missing for stored observations",
                    status_code=500,
                )

            return TimeSeries(
                location=Coordinates(latitude=station.latitude, longitude=station.longitude),
                variable=VariableQuantity(
                    code="water_level_observed",
                    unit="m",
                    description="In-situ tide-gauge water level",
                ),
                product_kind="observation",
                vertical_reference=station.reference_datum or "unknown",
                points=deduped,
                provenance=provenance,
                warnings=list(UHSLC_WARNINGS),
            )


def _require_utc(value: datetime, name: str) -> datetime:
    if value.tzinfo is None:
        raise AppError(
            "invalid_time",
            f"{name} must be timezone-aware UTC (ISO-8601 with offset or Z)",
            status_code=400,
        )
    return value.astimezone(UTC)


def _as_utc(value: datetime) -> datetime:
    """Normalize DB-returned timestamps (SQLite may drop tzinfo) to aware UTC."""
    if value.tzinfo is None:
        return value.replace(tzinfo=UTC)
    return value.astimezone(UTC)
