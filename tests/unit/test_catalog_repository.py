"""PostgreSQL/SQLite catalog repository tests (SQLite for CI)."""

from datetime import UTC, datetime

from sqlalchemy.orm import Session, sessionmaker

from open_metocean_api.adapters.uhslc.stations import get_allowed_station
from open_metocean_api.infrastructure.db.repository import CatalogRepository
from open_metocean_api.infrastructure.db.session import session_scope


def test_upsert_station_and_ingest_run(session_factory: sessionmaker[Session]) -> None:
    station = get_allowed_station("uhslc-161")
    assert station is not None
    start = datetime(2020, 1, 1, tzinfo=UTC)
    end = datetime(2020, 1, 2, tzinfo=UTC)
    with session_scope(session_factory) as session:
        repo = CatalogRepository(session)
        dataset = repo.upsert_uhslc_dataset()
        assert dataset.dataset_id == "global_hourly_rqds"
        record = repo.upsert_station(station, reference_datum="station datum")
        assert record.station_id == "uhslc-161"
        run = repo.record_ingest_run(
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
        again = repo.record_ingest_run(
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
        listed = repo.list_ingest_runs_for_station("uhslc-161")
        assert len(listed) == 1
