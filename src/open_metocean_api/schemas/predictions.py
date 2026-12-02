"""Tide prediction API response schemas."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class PredictionPointResponse(BaseModel):
    time: datetime
    value: float | None


class ConstituentAmplitudeResponse(BaseModel):
    name: str
    amplitude_m: float
    phase_deg: float


class TidePredictionResponse(BaseModel):
    product_kind: str = "harmonic_prediction"
    variable: str = "tidal_elevation"
    unit: str = "m"
    requested_latitude: float
    requested_longitude: float
    selected_latitude: float
    selected_longitude: float
    horizontal_datum: str = "WGS84"
    extraction_method: str
    distance_km: float
    reference_datum: str | None = None
    points: list[PredictionPointResponse] = Field(default_factory=list)
    constituents: list[ConstituentAmplitudeResponse] = Field(default_factory=list)
    provider_id: str
    dataset_id: str | None = None
    model_id: str | None = None
    model_version: str | None = None
    doi: str | None = None
    source_url: str | None = None
    attribution: str | None = None
    retrieved_at: datetime | None = None
    license_name: str | None = None
    license_url: str | None = None
    license_summary: str | None = None
    synthesis: str | None = None
    warnings: list[str] = Field(default_factory=list)
