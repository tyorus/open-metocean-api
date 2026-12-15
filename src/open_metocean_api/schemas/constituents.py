"""EOT20 constituent inventory response schemas."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ConstituentInfoResponse(BaseModel):
    name: str
    available: bool


class TideConstituentsResponse(BaseModel):
    provider_id: str
    dataset_id: str
    model_version: str
    doi: str | None = None
    source_url: str | None = None
    license_name: str | None = None
    license_url: str | None = None
    amplitude_native_unit: str
    phase_unit: str
    constituents: list[ConstituentInfoResponse] = Field(default_factory=list)
    count_available: int
    warnings: list[str] = Field(default_factory=list)
