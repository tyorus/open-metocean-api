"""Parquet storage for station observation time series.

Parquet is preferred over NetCDF for R2-A because UHSLC RQ data are
one-dimensional station time series (not multidimensional grids). Zarr/Dask
are not used.
"""

from __future__ import annotations

import hashlib
from datetime import UTC, datetime
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

from open_metocean_api.domain.models.metocean import DataPoint, TimeSeries


class ObservationParquetStore:
    """Read/write observation points on the local filesystem."""

    def __init__(self, root: Path) -> None:
        self.root = root
        self.root.mkdir(parents=True, exist_ok=True)

    def path_for(
        self,
        *,
        station_id: str,
        dataset_id: str,
        window_start: datetime,
        window_end: datetime,
    ) -> Path:
        start_token = window_start.astimezone(UTC).strftime("%Y%m%dT%H%M%SZ")
        end_token = window_end.astimezone(UTC).strftime("%Y%m%dT%H%M%SZ")
        station_dir = self.root / dataset_id / station_id
        station_dir.mkdir(parents=True, exist_ok=True)
        return station_dir / f"{start_token}_{end_token}.parquet"

    def write_series(
        self,
        series: TimeSeries,
        *,
        station_id: str,
        dataset_id: str,
        window_start: datetime,
        window_end: datetime,
    ) -> tuple[Path, str]:
        path = self.path_for(
            station_id=station_id,
            dataset_id=dataset_id,
            window_start=window_start,
            window_end=window_end,
        )
        table = pa.table(
            {
                "time": [p.time.astimezone(UTC).isoformat() for p in series.points],
                "value_m": [p.value for p in series.points],
                "quality": [p.quality for p in series.points],
            }
        )
        pq.write_table(table, path)
        checksum = hashlib.sha256(path.read_bytes()).hexdigest()
        return path, checksum

    def read_points(self, path: Path) -> list[DataPoint]:
        table = pq.read_table(path)
        times = table.column("time").to_pylist()
        values = table.column("value_m").to_pylist()
        qualities = table.column("quality").to_pylist()
        points: list[DataPoint] = []
        for time_s, value, quality in zip(times, values, qualities, strict=True):
            points.append(
                DataPoint(
                    time=datetime.fromisoformat(str(time_s)),
                    value=value,
                    quality=quality,
                )
            )
        return points
