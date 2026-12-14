"""Parquet-backed catalog repository (single-writer, atomic table replace)."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from open_metocean_api.adapters.eot20.constants import (
    EOT20_ATTRIBUTION,
    EOT20_DATASET_ID,
    EOT20_DOI,
    EOT20_LICENSE_NAME,
    EOT20_LICENSE_URL,
    EOT20_MODEL_VERSION,
    EOT20_PROVIDER_ID,
    EOT20_SOURCE_URL,
    SEA_SUBSET_LAT_MAX,
    SEA_SUBSET_LAT_MIN,
    SEA_SUBSET_LON_MAX,
    SEA_SUBSET_LON_MIN,
)
from open_metocean_api.adapters.uhslc.mapping import (
    UHSLC_CITATION,
    UHSLC_DATASET_ID,
    UHSLC_LICENSE_SUMMARY,
    UHSLC_LICENSE_URL,
    UHSLC_PROVIDER_ID,
    UHSLC_SOURCE_URL,
)
from open_metocean_api.adapters.uhslc.stations import UhslcStationSpec
from open_metocean_api.infrastructure.catalog.records import (
    DatasetRecord,
    IngestRunRecord,
    StationRecord,
)
from open_metocean_api.infrastructure.catalog.schemas import (
    DATASETS_SCHEMA,
    INGEST_RUNS_SCHEMA,
    STATIONS_SCHEMA,
)


class CatalogRepository:
    """Persistence API for stations, datasets, and ingest runs (Parquet files)."""

    def __init__(self, catalog_dir: Path) -> None:
        self._root = Path(catalog_dir)
        self._datasets_path = self._root / "datasets.parquet"
        self._stations_path = self._root / "stations.parquet"
        self._ingest_runs_path = self._root / "ingest_runs.parquet"

    def upsert_uhslc_dataset(self) -> DatasetRecord:
        rows = self._load_datasets()
        for row in rows:
            if row.dataset_id == UHSLC_DATASET_ID:
                return row
        record = DatasetRecord(
            dataset_id=UHSLC_DATASET_ID,
            provider_id=UHSLC_PROVIDER_ID,
            title="UHSLC Research Quality Hourly Tide Gauge Observations",
            product_kind="observation",
            license_name="UHSLC ERDDAP redistribution terms",
            license_url=UHSLC_LICENSE_URL,
            license_summary=UHSLC_LICENSE_SUMMARY,
            attribution=UHSLC_CITATION,
            source_url=UHSLC_SOURCE_URL,
        )
        rows.append(record)
        self._write_datasets(rows)
        return record

    def upsert_eot20_dataset(
        self,
        *,
        storage_path: str,
        metadata: dict[str, object] | None = None,
        checksum_sha256: str | None = None,
        constituents: list[str] | None = None,
    ) -> DatasetRecord:
        rows = self._load_datasets()
        coverage = (
            f"lat[{SEA_SUBSET_LAT_MIN},{SEA_SUBSET_LAT_MAX}], "
            f"lon[{SEA_SUBSET_LON_MIN},{SEA_SUBSET_LON_MAX}] (SEA subset or fixture)"
        )
        payload = json.dumps(metadata or {}, default=str)
        cons_json = json.dumps(constituents) if constituents is not None else None
        existing: DatasetRecord | None = None
        for row in rows:
            if row.dataset_id == EOT20_DATASET_ID:
                existing = row
                break
        if existing is None:
            existing = DatasetRecord(
                dataset_id=EOT20_DATASET_ID,
                provider_id=EOT20_PROVIDER_ID,
                title="EOT20 Ocean Tide Constituents (SEA subset)",
                product_kind="harmonic_prediction",
                license_name=EOT20_LICENSE_NAME,
                license_url=EOT20_LICENSE_URL,
                license_summary="CC BY 4.0 (DataCite DOI 10.17882/79489)",
                attribution=EOT20_ATTRIBUTION,
                source_url=EOT20_SOURCE_URL,
                doi=EOT20_DOI,
                version=EOT20_MODEL_VERSION,
                storage_path=storage_path,
                checksum_sha256=checksum_sha256,
                spatial_coverage=coverage,
                constituents_json=cons_json,
                metadata_json=payload,
                retrieved_at=datetime.now(UTC),
            )
            rows.append(existing)
        else:
            existing.storage_path = storage_path
            existing.checksum_sha256 = checksum_sha256 or existing.checksum_sha256
            existing.spatial_coverage = coverage
            if cons_json is not None:
                existing.constituents_json = cons_json
            existing.metadata_json = payload
            existing.retrieved_at = datetime.now(UTC)
            existing.doi = EOT20_DOI
            existing.version = EOT20_MODEL_VERSION
            existing.license_name = EOT20_LICENSE_NAME
            existing.license_url = EOT20_LICENSE_URL
            existing.attribution = EOT20_ATTRIBUTION
        self._write_datasets(rows)
        return existing

    def upsert_station(
        self,
        spec: UhslcStationSpec,
        *,
        reference_datum: str | None = None,
    ) -> StationRecord:
        rows = self._load_stations()
        existing: StationRecord | None = None
        for row in rows:
            if row.station_id == spec.station_id:
                existing = row
                break
        if existing is None:
            existing = StationRecord(
                station_id=spec.station_id,
                provider_id=UHSLC_PROVIDER_ID,
                provider_station_code=str(spec.uhslc_id),
                name=spec.name,
                country=spec.country,
                latitude=spec.latitude,
                longitude=spec.longitude,
                gloss_id=spec.gloss_id,
                notes=spec.notes,
                reference_datum=reference_datum,
            )
            rows.append(existing)
        else:
            existing.name = spec.name
            existing.country = spec.country
            existing.latitude = spec.latitude
            existing.longitude = spec.longitude
            existing.gloss_id = spec.gloss_id
            existing.notes = spec.notes
            if reference_datum is not None:
                existing.reference_datum = reference_datum
        self._write_stations(rows)
        return existing

    def list_stations(self) -> list[StationRecord]:
        rows = self._load_stations()
        return sorted(rows, key=lambda r: r.station_id)

    def get_station(self, station_id: str) -> StationRecord | None:
        for row in self._load_stations():
            if row.station_id == station_id:
                return row
        return None

    def find_ingest_run(
        self,
        *,
        station_id: str,
        dataset_id: str,
        window_start: datetime,
        window_end: datetime,
    ) -> IngestRunRecord | None:
        start = _as_utc(window_start)
        end = _as_utc(window_end)
        for row in self._load_ingest_runs():
            if (
                row.station_id == station_id
                and row.dataset_id == dataset_id
                and _as_utc(row.window_start) == start
                and _as_utc(row.window_end) == end
                and row.status == "completed"
            ):
                return row
        return None

    def record_ingest_run(
        self,
        *,
        station_id: str,
        dataset_id: str,
        provider_id: str,
        window_start: datetime,
        window_end: datetime,
        storage_path: str,
        point_count: int,
        retrieved_at: datetime,
        checksum_sha256: str | None,
        provenance: dict[str, object],
    ) -> IngestRunRecord:
        stations = {s.station_id for s in self._load_stations()}
        if station_id not in stations:
            msg = f"Cannot record ingest for unknown station_id '{station_id}'"
            raise ValueError(msg)

        rows = self._load_ingest_runs()
        payload = json.dumps(provenance, default=str)
        existing = self.find_ingest_run(
            station_id=station_id,
            dataset_id=dataset_id,
            window_start=window_start,
            window_end=window_end,
        )
        if existing is not None:
            for idx, row in enumerate(rows):
                if row.id == existing.id:
                    updated = IngestRunRecord(
                        id=existing.id,
                        station_id=station_id,
                        dataset_id=dataset_id,
                        provider_id=provider_id,
                        window_start=_as_utc(window_start),
                        window_end=_as_utc(window_end),
                        storage_path=storage_path,
                        point_count=point_count,
                        retrieved_at=_as_utc(retrieved_at),
                        checksum_sha256=checksum_sha256,
                        provenance_json=payload,
                        status="completed",
                    )
                    rows[idx] = updated
                    self._write_ingest_runs(rows)
                    return updated

        next_id = (max((r.id for r in rows), default=0) + 1) if rows else 1
        record = IngestRunRecord(
            id=next_id,
            station_id=station_id,
            dataset_id=dataset_id,
            provider_id=provider_id,
            window_start=_as_utc(window_start),
            window_end=_as_utc(window_end),
            storage_path=storage_path,
            point_count=point_count,
            retrieved_at=_as_utc(retrieved_at),
            checksum_sha256=checksum_sha256,
            provenance_json=payload,
            status="completed",
        )
        rows.append(record)
        self._write_ingest_runs(rows)
        return record

    def list_ingest_runs_for_station(self, station_id: str) -> list[IngestRunRecord]:
        rows = [
            row
            for row in self._load_ingest_runs()
            if row.station_id == station_id and row.status == "completed"
        ]
        return sorted(rows, key=lambda r: _as_utc(r.window_start))

    def _load_datasets(self) -> list[DatasetRecord]:
        table = _read_table(self._datasets_path, DATASETS_SCHEMA)
        if table is None:
            return []
        return [_dataset_from_row(table, i) for i in range(table.num_rows)]

    def _write_datasets(self, rows: list[DatasetRecord]) -> None:
        columns = {
            "dataset_id": [r.dataset_id for r in rows],
            "provider_id": [r.provider_id for r in rows],
            "title": [r.title for r in rows],
            "product_kind": [r.product_kind for r in rows],
            "license_name": [r.license_name for r in rows],
            "license_url": [r.license_url for r in rows],
            "license_summary": [r.license_summary for r in rows],
            "attribution": [r.attribution for r in rows],
            "source_url": [r.source_url for r in rows],
            "doi": [r.doi for r in rows],
            "version": [r.version for r in rows],
            "storage_path": [r.storage_path for r in rows],
            "checksum_sha256": [r.checksum_sha256 for r in rows],
            "spatial_coverage": [r.spatial_coverage for r in rows],
            "constituents_json": [r.constituents_json for r in rows],
            "metadata_json": [r.metadata_json for r in rows],
            "retrieved_at": [r.retrieved_at for r in rows],
        }
        _atomic_write_table(self._datasets_path, pa.table(columns, schema=DATASETS_SCHEMA))

    def _load_stations(self) -> list[StationRecord]:
        table = _read_table(self._stations_path, STATIONS_SCHEMA)
        if table is None:
            return []
        return [_station_from_row(table, i) for i in range(table.num_rows)]

    def _write_stations(self, rows: list[StationRecord]) -> None:
        columns = {
            "station_id": [r.station_id for r in rows],
            "provider_id": [r.provider_id for r in rows],
            "provider_station_code": [r.provider_station_code for r in rows],
            "name": [r.name for r in rows],
            "country": [r.country for r in rows],
            "latitude": [r.latitude for r in rows],
            "longitude": [r.longitude for r in rows],
            "horizontal_datum": [r.horizontal_datum for r in rows],
            "reference_datum": [r.reference_datum for r in rows],
            "gloss_id": [r.gloss_id for r in rows],
            "notes": [r.notes for r in rows],
        }
        _atomic_write_table(self._stations_path, pa.table(columns, schema=STATIONS_SCHEMA))

    def _load_ingest_runs(self) -> list[IngestRunRecord]:
        table = _read_table(self._ingest_runs_path, INGEST_RUNS_SCHEMA)
        if table is None:
            return []
        return [_ingest_from_row(table, i) for i in range(table.num_rows)]

    def _write_ingest_runs(self, rows: list[IngestRunRecord]) -> None:
        columns = {
            "id": [r.id for r in rows],
            "station_id": [r.station_id for r in rows],
            "dataset_id": [r.dataset_id for r in rows],
            "provider_id": [r.provider_id for r in rows],
            "window_start": [r.window_start for r in rows],
            "window_end": [r.window_end for r in rows],
            "storage_path": [r.storage_path for r in rows],
            "point_count": [r.point_count for r in rows],
            "status": [r.status for r in rows],
            "retrieved_at": [r.retrieved_at for r in rows],
            "checksum_sha256": [r.checksum_sha256 for r in rows],
            "provenance_json": [r.provenance_json for r in rows],
        }
        _atomic_write_table(self._ingest_runs_path, pa.table(columns, schema=INGEST_RUNS_SCHEMA))


def _as_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=UTC)
    return value.astimezone(UTC)


def _read_table(path: Path, expected: pa.Schema) -> pa.Table | None:
    if not path.exists():
        return None
    table = pq.read_table(path)
    if table.schema.equals(expected, check_metadata=False):
        return table
    # Allow field-compatible tables (e.g. nullability) via cast when names match.
    try:
        return table.cast(expected)
    except (pa.ArrowInvalid, pa.ArrowNotImplementedError, pa.ArrowTypeError) as exc:
        msg = f"Catalog schema mismatch for {path}: expected {expected}, got {table.schema}"
        raise ValueError(msg) from exc


def _atomic_write_table(path: Path, table: pa.Table) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    pq.write_table(table, tmp)
    tmp.replace(path)


def _scalar(table: pa.Table, column: str, index: int) -> object:
    value = table.column(column)[index].as_py()
    return value


def _dataset_from_row(table: pa.Table, index: int) -> DatasetRecord:
    retrieved = _scalar(table, "retrieved_at", index)
    return DatasetRecord(
        dataset_id=str(_scalar(table, "dataset_id", index)),
        provider_id=str(_scalar(table, "provider_id", index)),
        title=str(_scalar(table, "title", index)),
        product_kind=str(_scalar(table, "product_kind", index)),
        license_name=_optional_str(_scalar(table, "license_name", index)),
        license_url=_optional_str(_scalar(table, "license_url", index)),
        license_summary=_optional_str(_scalar(table, "license_summary", index)),
        attribution=_optional_str(_scalar(table, "attribution", index)),
        source_url=_optional_str(_scalar(table, "source_url", index)),
        doi=_optional_str(_scalar(table, "doi", index)),
        version=_optional_str(_scalar(table, "version", index)),
        storage_path=_optional_str(_scalar(table, "storage_path", index)),
        checksum_sha256=_optional_str(_scalar(table, "checksum_sha256", index)),
        spatial_coverage=_optional_str(_scalar(table, "spatial_coverage", index)),
        constituents_json=_optional_str(_scalar(table, "constituents_json", index)),
        metadata_json=_optional_str(_scalar(table, "metadata_json", index)),
        retrieved_at=_optional_datetime(retrieved),
    )


def _station_from_row(table: pa.Table, index: int) -> StationRecord:
    return StationRecord(
        station_id=str(_scalar(table, "station_id", index)),
        provider_id=str(_scalar(table, "provider_id", index)),
        provider_station_code=str(_scalar(table, "provider_station_code", index)),
        name=str(_scalar(table, "name", index)),
        country=str(_scalar(table, "country", index)),
        latitude=_require_float(_scalar(table, "latitude", index)),
        longitude=_require_float(_scalar(table, "longitude", index)),
        horizontal_datum=str(_scalar(table, "horizontal_datum", index) or "WGS84"),
        reference_datum=_optional_str(_scalar(table, "reference_datum", index)),
        gloss_id=_optional_int(_scalar(table, "gloss_id", index)),
        notes=_optional_str(_scalar(table, "notes", index)),
    )


def _ingest_from_row(table: pa.Table, index: int) -> IngestRunRecord:
    return IngestRunRecord(
        id=_require_int(_scalar(table, "id", index)),
        station_id=str(_scalar(table, "station_id", index)),
        dataset_id=str(_scalar(table, "dataset_id", index)),
        provider_id=str(_scalar(table, "provider_id", index)),
        window_start=_require_datetime(_scalar(table, "window_start", index)),
        window_end=_require_datetime(_scalar(table, "window_end", index)),
        storage_path=str(_scalar(table, "storage_path", index)),
        point_count=_require_int(_scalar(table, "point_count", index)),
        status=str(_scalar(table, "status", index)),
        retrieved_at=_require_datetime(_scalar(table, "retrieved_at", index)),
        checksum_sha256=_optional_str(_scalar(table, "checksum_sha256", index)),
        provenance_json=_optional_str(_scalar(table, "provenance_json", index)),
    )


def _optional_str(value: object) -> str | None:
    if value is None:
        return None
    return str(value)


def _optional_int(value: object) -> int | None:
    if value is None:
        return None
    if isinstance(value, bool):
        msg = f"Expected int, got bool {value!r}"
        raise TypeError(msg)
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value)
    if isinstance(value, str):
        return int(value)
    msg = f"Expected int, got {type(value)!r}"
    raise TypeError(msg)


def _require_int(value: object) -> int:
    result = _optional_int(value)
    if result is None:
        msg = "Expected int, got None"
        raise TypeError(msg)
    return result


def _require_float(value: object) -> float:
    if isinstance(value, bool):
        msg = f"Expected float, got bool {value!r}"
        raise TypeError(msg)
    if isinstance(value, int | float):
        return float(value)
    if isinstance(value, str):
        return float(value)
    msg = f"Expected float, got {type(value)!r}"
    raise TypeError(msg)


def _require_datetime(value: object) -> datetime:
    if isinstance(value, datetime):
        return _as_utc(value)
    msg = f"Expected datetime, got {type(value)!r}"
    raise TypeError(msg)


def _optional_datetime(value: object) -> datetime | None:
    if value is None:
        return None
    return _require_datetime(value)
