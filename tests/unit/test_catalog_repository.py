"""Parquet catalog repository tests."""

from datetime import UTC, datetime
from pathlib import Path

from open_metocean_api.adapters.uhslc.stations import get_allowed_station
from open_metocean_api.infrastructure.catalog import CatalogRepository


def test_upsert_station_and_ingest_run(tmp_path: Path) -> None:
    catalog = CatalogRepository(tmp_path / "catalog")
    station = get_allowed_station("uhslc-161")
    assert station is not None
    start = datetime(2020, 1, 1, tzinfo=UTC)
    end = datetime(2020, 1, 2, tzinfo=UTC)

    dataset = catalog.upsert_uhslc_dataset()
    assert dataset.dataset_id == "global_hourly_rqds"
    record = catalog.upsert_station(station, reference_datum="station datum")
    assert record.station_id == "uhslc-161"
    run = catalog.record_ingest_run(
        station_id=station.station_id,
        dataset_id=dataset.dataset_id,
        provider_id="uhslc",
        window_start=start,
        window_end=end,
        storage_path="/tmp/example.parquet",
        point_count=3,
        retrieved_at=datetime(2020, 1, 2, tzinfo=UTC),
        checksum_sha256="abc",
        provenance={"provider_id": "uhslc"},
    )
    assert run.point_count == 3
    again = catalog.record_ingest_run(
        station_id=station.station_id,
        dataset_id=dataset.dataset_id,
        provider_id="uhslc",
        window_start=start,
        window_end=end,
        storage_path="/tmp/example2.parquet",
        point_count=5,
        retrieved_at=datetime(2020, 1, 3, tzinfo=UTC),
        checksum_sha256="def",
        provenance={"provider_id": "uhslc"},
    )
    assert again.id == run.id
    assert again.point_count == 5
    listed = catalog.list_ingest_runs_for_station("uhslc-161")
    assert len(listed) == 1
    # Reload from disk to confirm persistence.
    reloaded = CatalogRepository(tmp_path / "catalog")
    assert reloaded.get_station("uhslc-161") is not None
    assert len(reloaded.list_ingest_runs_for_station("uhslc-161")) == 1
