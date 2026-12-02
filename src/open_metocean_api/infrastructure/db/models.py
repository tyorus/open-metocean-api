"""SQLAlchemy ORM models for catalog, stations, ingest, and provenance."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """Declarative base for catalog tables."""


class DatasetRecord(Base):
    __tablename__ = "datasets"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    dataset_id: Mapped[str] = mapped_column(String(128), unique=True, index=True)
    provider_id: Mapped[str] = mapped_column(String(64), index=True)
    title: Mapped[str] = mapped_column(String(256))
    product_kind: Mapped[str] = mapped_column(String(64))
    license_name: Mapped[str | None] = mapped_column(String(256), nullable=True)
    license_url: Mapped[str | None] = mapped_column(String(512), nullable=True)
    license_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    attribution: Mapped[str | None] = mapped_column(Text, nullable=True)
    source_url: Mapped[str | None] = mapped_column(String(512), nullable=True)
    # Additive Track B fields (nullable; UHSLC rows leave these null).
    doi: Mapped[str | None] = mapped_column(String(128), nullable=True)
    version: Mapped[str | None] = mapped_column(String(64), nullable=True)
    storage_path: Mapped[str | None] = mapped_column(String(1024), nullable=True)
    checksum_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    spatial_coverage: Mapped[str | None] = mapped_column(Text, nullable=True)
    constituents_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    metadata_json: Mapped[str | None] = mapped_column(Text, nullable=True)
    retrieved_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class StationRecord(Base):
    __tablename__ = "stations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    station_id: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    provider_id: Mapped[str] = mapped_column(String(64), index=True)
    provider_station_code: Mapped[str] = mapped_column(String(64))
    name: Mapped[str] = mapped_column(String(256))
    country: Mapped[str] = mapped_column(String(128))
    latitude: Mapped[float] = mapped_column(Float)
    longitude: Mapped[float] = mapped_column(Float)
    horizontal_datum: Mapped[str] = mapped_column(String(32), default="WGS84")
    reference_datum: Mapped[str | None] = mapped_column(String(128), nullable=True)
    gloss_id: Mapped[int | None] = mapped_column(Integer, nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    ingest_runs: Mapped[list[IngestRunRecord]] = relationship(back_populates="station")


class IngestRunRecord(Base):
    __tablename__ = "ingest_runs"
    __table_args__ = (
        UniqueConstraint(
            "station_id",
            "dataset_id",
            "window_start",
            "window_end",
            name="uq_ingest_window",
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    station_id: Mapped[str] = mapped_column(
        String(64), ForeignKey("stations.station_id"), index=True
    )
    dataset_id: Mapped[str] = mapped_column(String(128), index=True)
    provider_id: Mapped[str] = mapped_column(String(64))
    window_start: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    window_end: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    storage_path: Mapped[str] = mapped_column(String(1024))
    point_count: Mapped[int] = mapped_column(Integer, default=0)
    status: Mapped[str] = mapped_column(String(32), default="completed")
    retrieved_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    checksum_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    provenance_json: Mapped[str | None] = mapped_column(Text, nullable=True)

    station: Mapped[StationRecord] = relationship(back_populates="ingest_runs")
