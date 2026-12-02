"""UHSLC ERDDAP HTTP client for Research Quality hourly observations."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import httpx

from open_metocean_api.adapters.uhslc.mapping import (
    UHSLC_DATASET_ID,
    UHSLC_SOURCE_URL,
    build_observation_series,
)
from open_metocean_api.adapters.uhslc.stations import UhslcStationSpec
from open_metocean_api.domain.models.metocean import TimeSeries


class UhslcUpstreamError(Exception):
    """Raised when UHSLC/ERDDAP access or payload validation fails."""

    def __init__(self, message: str, *, details: dict[str, Any] | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.details = details or {}


class UhslcErddapClient:
    """Acquire UHSLC RQ hourly observations for allow-listed stations.

    Network access is used only by acquisition workflows. API serving reads local
    storage and must not silently call this client unless explicitly configured.
    """

    def __init__(
        self,
        *,
        base_url: str = "https://uhslc.soest.hawaii.edu/erddap/tabledap",
        dataset_id: str = UHSLC_DATASET_ID,
        timeout_seconds: float = 30.0,
        max_retries: int = 2,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.dataset_id = dataset_id
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self._transport = transport

    def fetch_observations(
        self,
        station: UhslcStationSpec,
        *,
        start: datetime,
        end: datetime,
    ) -> TimeSeries:
        """Fetch and map a windowed observation series for one station."""
        if start.tzinfo is None or end.tzinfo is None:
            raise UhslcUpstreamError("start and end must be timezone-aware UTC")
        start_utc = start.astimezone(UTC)
        end_utc = end.astimezone(UTC)
        if end_utc <= start_utc:
            raise UhslcUpstreamError("end must be after start")

        payload = self._get_json(self._observations_url(station.uhslc_id, start_utc, end_utc))
        rows, reference_datum = self._parse_table_payload(payload, station.uhslc_id)
        return build_observation_series(
            station,
            rows,
            reference_datum=reference_datum,
            retrieved_at=datetime.now(UTC),
            is_synthetic=False,
        )

    def load_fixture(self, path: Path, station: UhslcStationSpec) -> TimeSeries:
        """Load an ERDDAP-like JSON fixture for offline tests."""
        payload = json.loads(path.read_text(encoding="utf-8"))
        rows, reference_datum = self._parse_table_payload(payload, station.uhslc_id)
        return build_observation_series(
            station,
            rows,
            reference_datum=reference_datum,
            retrieved_at=datetime.now(UTC),
            is_synthetic=True,
        )

    def _observations_url(self, uhslc_id: int, start: datetime, end: datetime) -> str:
        start_s = start.strftime("%Y-%m-%dT%H:%M:%SZ")
        end_s = end.strftime("%Y-%m-%dT%H:%M:%SZ")
        # Constraint order follows ERDDAP tabledap conventions.
        return (
            f"{self.base_url}/{self.dataset_id}.json"
            f"?sea_level,time,quality,latitude,longitude,station_name,station_country,"
            f"uhslc_id,version,gloss_id,ssc_id,reference_datum"
            f"&uhslc_id={uhslc_id}"
            f"&time>={start_s}"
            f"&time<={end_s}"
            f"&orderBy(%22time%22)"
        )

    def _get_json(self, url: str) -> dict[str, Any]:
        last_error: Exception | None = None
        attempts = self.max_retries + 1
        for _ in range(attempts):
            try:
                with httpx.Client(
                    timeout=self.timeout_seconds,
                    transport=self._transport,
                ) as client:
                    response = client.get(url)
                    response.raise_for_status()
                    payload = response.json()
                    if not isinstance(payload, dict):
                        raise UhslcUpstreamError(
                            "UHSLC response was not a JSON object",
                            details={"url": url},
                        )
                    return payload
            except (httpx.HTTPError, ValueError, UhslcUpstreamError) as exc:
                last_error = exc
        raise UhslcUpstreamError(
            f"UHSLC request failed after retries: {last_error}",
            details={"url": url, "source": UHSLC_SOURCE_URL},
        ) from last_error

    def _parse_table_payload(
        self,
        payload: dict[str, Any],
        expected_uhslc_id: int,
    ) -> tuple[list[dict[str, Any]], str | None]:
        table = payload.get("table")
        if not isinstance(table, dict):
            raise UhslcUpstreamError("Missing ERDDAP table object in response")
        column_names = table.get("columnNames")
        rows_raw = table.get("rows")
        if not isinstance(column_names, list) or not isinstance(rows_raw, list):
            raise UhslcUpstreamError("ERDDAP table missing columnNames/rows")

        rows: list[dict[str, Any]] = []
        reference_datum: str | None = None
        seen_times: set[str] = set()
        for raw in rows_raw:
            if not isinstance(raw, list) or len(raw) != len(column_names):
                raise UhslcUpstreamError("ERDDAP row width does not match columns")
            row = dict(zip(column_names, raw, strict=True))
            uhslc_id = row.get("uhslc_id")
            if uhslc_id is not None and int(uhslc_id) != expected_uhslc_id:
                raise UhslcUpstreamError(
                    "Unexpected uhslc_id in response",
                    details={"expected": expected_uhslc_id, "got": uhslc_id},
                )
            time_key = str(row.get("time"))
            if time_key in seen_times:
                continue
            seen_times.add(time_key)
            if reference_datum is None and row.get("reference_datum"):
                reference_datum = str(row["reference_datum"])
            rows.append(row)
        return rows, reference_datum
