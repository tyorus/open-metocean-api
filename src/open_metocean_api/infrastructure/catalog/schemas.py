"""Versioned PyArrow schemas for the Parquet catalog tables."""

from __future__ import annotations

import pyarrow as pa

DATASETS_SCHEMA = pa.schema(
    [
        ("dataset_id", pa.string()),
        ("provider_id", pa.string()),
        ("title", pa.string()),
        ("product_kind", pa.string()),
        ("license_name", pa.string()),
        ("license_url", pa.string()),
        ("license_summary", pa.string()),
        ("attribution", pa.string()),
        ("source_url", pa.string()),
        ("doi", pa.string()),
        ("version", pa.string()),
        ("storage_path", pa.string()),
        ("checksum_sha256", pa.string()),
        ("spatial_coverage", pa.string()),
        ("constituents_json", pa.string()),
        ("metadata_json", pa.string()),
        ("retrieved_at", pa.timestamp("us", tz="UTC")),
    ]
)

STATIONS_SCHEMA = pa.schema(
    [
        ("station_id", pa.string()),
        ("provider_id", pa.string()),
        ("provider_station_code", pa.string()),
        ("name", pa.string()),
        ("country", pa.string()),
        ("latitude", pa.float64()),
        ("longitude", pa.float64()),
        ("horizontal_datum", pa.string()),
        ("reference_datum", pa.string()),
        ("gloss_id", pa.int64()),
        ("notes", pa.string()),
    ]
)

INGEST_RUNS_SCHEMA = pa.schema(
    [
        ("id", pa.int64()),
        ("station_id", pa.string()),
        ("dataset_id", pa.string()),
        ("provider_id", pa.string()),
        ("window_start", pa.timestamp("us", tz="UTC")),
        ("window_end", pa.timestamp("us", tz="UTC")),
        ("storage_path", pa.string()),
        ("point_count", pa.int64()),
        ("status", pa.string()),
        ("retrieved_at", pa.timestamp("us", tz="UTC")),
        ("checksum_sha256", pa.string()),
        ("provenance_json", pa.string()),
    ]
)

SCHEMA_VERSION = 1
