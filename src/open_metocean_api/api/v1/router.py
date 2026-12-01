"""Aggregate API v1 routers."""

from fastapi import APIRouter

from open_metocean_api.api.v1 import health

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health.router)
