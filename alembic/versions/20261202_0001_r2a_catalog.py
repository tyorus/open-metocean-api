"""R2-A catalog tables: datasets, stations, ingest_runs.

Revision ID: 20261202_0001
Revises:
Create Date: 2026-12-02

"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20261202_0001"
down_revision: str | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "datasets",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("dataset_id", sa.String(length=128), nullable=False),
        sa.Column("provider_id", sa.String(length=64), nullable=False),
        sa.Column("title", sa.String(length=256), nullable=False),
        sa.Column("product_kind", sa.String(length=64), nullable=False),
        sa.Column("license_name", sa.String(length=256), nullable=True),
        sa.Column("license_url", sa.String(length=512), nullable=True),
        sa.Column("license_summary", sa.Text(), nullable=True),
        sa.Column("attribution", sa.Text(), nullable=True),
        sa.Column("source_url", sa.String(length=512), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("dataset_id"),
    )
    op.create_index("ix_datasets_dataset_id", "datasets", ["dataset_id"])
    op.create_index("ix_datasets_provider_id", "datasets", ["provider_id"])

    op.create_table(
        "stations",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("station_id", sa.String(length=64), nullable=False),
        sa.Column("provider_id", sa.String(length=64), nullable=False),
        sa.Column("provider_station_code", sa.String(length=64), nullable=False),
        sa.Column("name", sa.String(length=256), nullable=False),
        sa.Column("country", sa.String(length=128), nullable=False),
        sa.Column("latitude", sa.Float(), nullable=False),
        sa.Column("longitude", sa.Float(), nullable=False),
        sa.Column(
            "horizontal_datum",
            sa.String(length=32),
            nullable=False,
            server_default="WGS84",
        ),
        sa.Column("reference_datum", sa.String(length=128), nullable=True),
        sa.Column("gloss_id", sa.Integer(), nullable=True),
        sa.Column("notes", sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("station_id"),
    )
    op.create_index("ix_stations_station_id", "stations", ["station_id"])
    op.create_index("ix_stations_provider_id", "stations", ["provider_id"])

    op.create_table(
        "ingest_runs",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("station_id", sa.String(length=64), nullable=False),
        sa.Column("dataset_id", sa.String(length=128), nullable=False),
        sa.Column("provider_id", sa.String(length=64), nullable=False),
        sa.Column("window_start", sa.DateTime(timezone=True), nullable=False),
        sa.Column("window_end", sa.DateTime(timezone=True), nullable=False),
        sa.Column("storage_path", sa.String(length=1024), nullable=False),
        sa.Column("point_count", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("retrieved_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("checksum_sha256", sa.String(length=64), nullable=True),
        sa.Column("provenance_json", sa.Text(), nullable=True),
        sa.ForeignKeyConstraint(["station_id"], ["stations.station_id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint(
            "station_id",
            "dataset_id",
            "window_start",
            "window_end",
            name="uq_ingest_window",
        ),
    )
    op.create_index("ix_ingest_runs_station_id", "ingest_runs", ["station_id"])
    op.create_index("ix_ingest_runs_dataset_id", "ingest_runs", ["dataset_id"])


def downgrade() -> None:
    op.drop_index("ix_ingest_runs_dataset_id", table_name="ingest_runs")
    op.drop_index("ix_ingest_runs_station_id", table_name="ingest_runs")
    op.drop_table("ingest_runs")
    op.drop_index("ix_stations_provider_id", table_name="stations")
    op.drop_index("ix_stations_station_id", table_name="stations")
    op.drop_table("stations")
    op.drop_index("ix_datasets_provider_id", table_name="datasets")
    op.drop_index("ix_datasets_dataset_id", table_name="datasets")
    op.drop_table("datasets")
