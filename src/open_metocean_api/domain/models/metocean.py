"""Minimal scientific domain models for metocean quantities.

Conventions established here are intentional and narrow:

- Horizontal positions use WGS84 latitude/longitude in decimal degrees.
- Timestamps that appear in domain series must be timezone-aware UTC.
- Units are explicit strings; no silent unit conversion is performed.
- Missing values remain ``None`` and are never coerced into numeric observations.

Broader CRS, calendar, and datum conventions are not claimed as fully solved.
"""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class Coordinates(BaseModel):
    """Geographic point in WGS84 decimal degrees."""

    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    horizontal_datum: str = Field(
        default="WGS84",
        description="Horizontal reference. Default WGS84 is the current project convention.",
    )


class VariableQuantity(BaseModel):
    """A physical variable identity with an explicit unit."""

    code: str = Field(min_length=1, description="Canonical variable code, e.g. sea_level")
    unit: str = Field(min_length=1, description="Unit symbol or label, e.g. m")
    description: str | None = None


class Provenance(BaseModel):
    """Traceability metadata for a dataset or derived series."""

    provider_id: str = Field(min_length=1)
    dataset_id: str | None = None
    model_id: str | None = None
    model_version: str | None = None
    native_variable: str | None = None
    source_url: str | None = None
    attribution: str | None = None
    retrieved_at: datetime | None = Field(
        default=None,
        description="UTC time when upstream data was retrieved or fixture was loaded.",
    )
    license_name: str | None = None
    license_url: str | None = None
    license_summary: str | None = None
    is_synthetic: bool = Field(
        default=False,
        description="True when values are synthetic/test fixtures, not observations.",
    )

    @field_validator("retrieved_at")
    @classmethod
    def require_utc_retrieved_at(cls, value: datetime | None) -> datetime | None:
        if value is None:
            return None
        if value.tzinfo is None:
            msg = "retrieved_at must be timezone-aware UTC"
            raise ValueError(msg)
        return value.astimezone(UTC)


class DataPoint(BaseModel):
    """Single time/value sample. Missing measurements use value=None."""

    time: datetime
    value: float | None = None
    quality: Literal["unknown", "raw", "preliminary", "verified"] = "unknown"

    @field_validator("time")
    @classmethod
    def require_utc(cls, value: datetime) -> datetime:
        if value.tzinfo is None:
            msg = "time must be timezone-aware UTC"
            raise ValueError(msg)
        return value.astimezone(UTC)


class TimeSeries(BaseModel):
    """Canonical point time series envelope used by future adapters."""

    location: Coordinates
    variable: VariableQuantity
    product_kind: Literal[
        "observation",
        "model_forecast",
        "model_hindcast",
        "harmonic_prediction",
        "tidal_event",
        "constituent_set",
        "synthetic",
    ]
    vertical_reference: str | None = Field(
        default=None,
        description=(
            "Vertical reference label when known; None if unknown. Never invent chart datum."
        ),
    )
    points: list[DataPoint]
    provenance: Provenance
    warnings: list[str] = Field(default_factory=list)
