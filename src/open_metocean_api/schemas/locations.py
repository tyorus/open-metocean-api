"""Location / nearest-station response schemas."""

from __future__ import annotations

from pydantic import BaseModel, Field

from open_metocean_api.schemas.stations import StationResponse


class NearestStationResponse(BaseModel):
    station: StationResponse
    distance_km: float = Field(..., description="Great-circle distance in kilometres")
    requested_latitude: float
    requested_longitude: float
    horizontal_datum: str = "WGS84"
