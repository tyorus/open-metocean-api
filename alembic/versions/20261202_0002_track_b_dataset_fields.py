"""Track B additive dataset catalog fields for EOT20 metadata.

Revision ID: 20261202_0002
Revises: 20261202_0001
Create Date: 2026-12-02

Does not alter R2-A stations/ingest_runs observation schema behaviour.
"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "20261202_0002"
down_revision: str | None = "20261202_0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("datasets", sa.Column("doi", sa.String(length=128), nullable=True))
    op.add_column("datasets", sa.Column("version", sa.String(length=64), nullable=True))
    op.add_column("datasets", sa.Column("storage_path", sa.String(length=1024), nullable=True))
    op.add_column("datasets", sa.Column("checksum_sha256", sa.String(length=64), nullable=True))
    op.add_column("datasets", sa.Column("spatial_coverage", sa.Text(), nullable=True))
    op.add_column("datasets", sa.Column("constituents_json", sa.Text(), nullable=True))
    op.add_column("datasets", sa.Column("metadata_json", sa.Text(), nullable=True))
    op.add_column(
        "datasets",
        sa.Column("retrieved_at", sa.DateTime(timezone=True), nullable=True),
    )


def downgrade() -> None:
    op.drop_column("datasets", "retrieved_at")
    op.drop_column("datasets", "metadata_json")
    op.drop_column("datasets", "constituents_json")
    op.drop_column("datasets", "spatial_coverage")
    op.drop_column("datasets", "checksum_sha256")
    op.drop_column("datasets", "storage_path")
    op.drop_column("datasets", "version")
    op.drop_column("datasets", "doi")
