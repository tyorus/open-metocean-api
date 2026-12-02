"""Observation API response schemas."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class ObservationPointResponse(BaseModel):
    time: datetime
    value: float | None
    quality: str


class ObservationSeriesResponse(BaseModel):
    station_id: str
    product_kind: str = "observation"
    variable: str = "water_level_observed"
    unit: str = "m"
    latitude: float
    longitude: float
    horizontal_datum: str = "WGS84"
    reference_datum: str | None = None
    points: list[ObservationPointResponse] = Field(default_factory=list)
    provider_id: str
    dataset_id: str | None = None
    native_variable: str | None = None
    source_url: str | None = None
    attribution: str | None = None
    retrieved_at: datetime | None = None
    license_name: str | None = None
    license_url: str | None = None
    license_summary: str | None = None
    warnings: list[str] = Field(default_factory=list)
