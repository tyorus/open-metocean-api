"""Station response schemas."""

from __future__ import annotations

from pydantic import BaseModel, Field


class StationResponse(BaseModel):
    station_id: str
    provider_id: str
    provider_station_code: str
    name: str
    country: str
    latitude: float
    longitude: float
    horizontal_datum: str = "WGS84"
    reference_datum: str | None = None
    gloss_id: int | None = None
    notes: str | None = None


class StationListResponse(BaseModel):
    stations: list[StationResponse] = Field(default_factory=list)
    count: int
