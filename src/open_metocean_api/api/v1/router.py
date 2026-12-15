"""Aggregate API v1 routers."""

from fastapi import APIRouter

from open_metocean_api.api.v1 import health, locations, observations, predictions, stations

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router)
api_router.include_router(stations.router)
api_router.include_router(locations.router)
api_router.include_router(observations.router)
api_router.include_router(predictions.router)
