"""Versioned health endpoint under /api/v1."""

from fastapi import APIRouter

from open_metocean_api import __version__
from open_metocean_api.schemas.health import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def get_v1_health() -> HealthResponse:
    """Return process liveness information for the versioned API."""
    return HealthResponse(status="ok", version=__version__)
