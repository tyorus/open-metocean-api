"""Unversioned health endpoint."""

from fastapi import APIRouter

from open_metocean_api import __version__
from open_metocean_api.schemas.health import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def get_health() -> HealthResponse:
    """Return process liveness information."""
    return HealthResponse(status="ok", version=__version__)
