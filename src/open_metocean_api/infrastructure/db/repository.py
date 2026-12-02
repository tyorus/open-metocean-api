"""Catalog repository boundary over SQLAlchemy sessions."""

from __future__ import annotations

import json
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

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
from open_metocean_api.infrastructure.db.models import (
    DatasetRecord,
    IngestRunRecord,
    StationRecord,
)


class CatalogRepository:
    """Persistence API for stations, datasets, and ingest runs."""

    def __init__(self, session: Session) -> None:
        self._session = session

    def upsert_uhslc_dataset(self) -> DatasetRecord:
        existing = self._session.scalar(
            select(DatasetRecord).where(DatasetRecord.dataset_id == UHSLC_DATASET_ID)
        )
        if existing is not None:
            return existing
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
        self._session.add(record)
        self._session.flush()
        return record

    def upsert_eot20_dataset(
        self,
        *,
        storage_path: str,
        metadata: dict[str, object] | None = None,
        checksum_sha256: str | None = None,
        constituents: list[str] | None = None,
    ) -> DatasetRecord:
        existing = self._session.scalar(
            select(DatasetRecord).where(DatasetRecord.dataset_id == EOT20_DATASET_ID)
        )
        coverage = (
            f"lat[{SEA_SUBSET_LAT_MIN},{SEA_SUBSET_LAT_MAX}], "
            f"lon[{SEA_SUBSET_LON_MIN},{SEA_SUBSET_LON_MAX}] (SEA subset or fixture)"
        )
        payload = json.dumps(metadata or {}, default=str)
        cons_json = json.dumps(constituents) if constituents is not None else None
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
            self._session.add(existing)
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
        self._session.flush()
        return existing

    def upsert_station(
        self,
        spec: UhslcStationSpec,
        *,
        reference_datum: str | None = None,
    ) -> StationRecord:
        existing = self._session.scalar(
            select(StationRecord).where(StationRecord.station_id == spec.station_id)
        )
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
            self._session.add(existing)
        else:
            existing.name = spec.name
            existing.country = spec.country
            existing.latitude = spec.latitude
            existing.longitude = spec.longitude
            existing.gloss_id = spec.gloss_id
            existing.notes = spec.notes
            if reference_datum is not None:
                existing.reference_datum = reference_datum
        self._session.flush()
        return existing

    def list_stations(self) -> list[StationRecord]:
        return list(
            self._session.scalars(select(StationRecord).order_by(StationRecord.station_id)).all()
        )

    def get_station(self, station_id: str) -> StationRecord | None:
        return self._session.scalar(
            select(StationRecord).where(StationRecord.station_id == station_id)
        )

    def find_ingest_run(
        self,
        *,
        station_id: str,
        dataset_id: str,
        window_start: datetime,
        window_end: datetime,
    ) -> IngestRunRecord | None:
        return self._session.scalar(
            select(IngestRunRecord).where(
                IngestRunRecord.station_id == station_id,
                IngestRunRecord.dataset_id == dataset_id,
                IngestRunRecord.window_start == window_start,
                IngestRunRecord.window_end == window_end,
                IngestRunRecord.status == "completed",
            )
        )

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
        existing = self.find_ingest_run(
            station_id=station_id,
            dataset_id=dataset_id,
            window_start=window_start,
            window_end=window_end,
        )
        payload = json.dumps(provenance, default=str)
        if existing is not None:
            existing.storage_path = storage_path
            existing.point_count = point_count
            existing.retrieved_at = retrieved_at
            existing.checksum_sha256 = checksum_sha256
            existing.provenance_json = payload
            existing.status = "completed"
            self._session.flush()
            return existing
        record = IngestRunRecord(
            station_id=station_id,
            dataset_id=dataset_id,
            provider_id=provider_id,
            window_start=window_start,
            window_end=window_end,
            storage_path=storage_path,
            point_count=point_count,
            retrieved_at=retrieved_at,
            checksum_sha256=checksum_sha256,
            provenance_json=payload,
            status="completed",
        )
        self._session.add(record)
        self._session.flush()
        return record

    def list_ingest_runs_for_station(self, station_id: str) -> list[IngestRunRecord]:
        return list(
            self._session.scalars(
                select(IngestRunRecord)
                .where(
                    IngestRunRecord.station_id == station_id,
                    IngestRunRecord.status == "completed",
                )
                .order_by(IngestRunRecord.window_start)
            ).all()
        )
