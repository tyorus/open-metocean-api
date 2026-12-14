"""In-memory catalog record types (Parquet-backed)."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass
class DatasetRecord:
    dataset_id: str
    provider_id: str
    title: str
    product_kind: str
    license_name: str | None = None
    license_url: str | None = None
    license_summary: str | None = None
    attribution: str | None = None
    source_url: str | None = None
    doi: str | None = None
    version: str | None = None
    storage_path: str | None = None
    checksum_sha256: str | None = None
    spatial_coverage: str | None = None
    constituents_json: str | None = None
    metadata_json: str | None = None
    retrieved_at: datetime | None = None


@dataclass
class StationRecord:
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


@dataclass
class IngestRunRecord:
    id: int
    station_id: str
    dataset_id: str
    provider_id: str
    window_start: datetime
    window_end: datetime
    storage_path: str
    point_count: int
    retrieved_at: datetime
    status: str = "completed"
    checksum_sha256: str | None = None
    provenance_json: str | None = None
