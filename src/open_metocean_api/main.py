"""FastAPI application entry point."""

from fastapi import FastAPI

from open_metocean_api import __version__
from open_metocean_api.api.health import router as root_health_router
from open_metocean_api.api.v1.router import api_router
from open_metocean_api.config import Settings, get_settings
from open_metocean_api.core.exceptions import register_exception_handlers


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create and configure the FastAPI application."""
    resolved = settings or get_settings()
    app = FastAPI(
        title=resolved.app_name,
        version=__version__,
        description=(
            "Provider-independent metocean API. "
            "Current release exposes health endpoints only."
        ),
    )
    app.state.settings = resolved
    register_exception_handlers(app)
    app.include_router(root_health_router)
    app.include_router(api_router)
    return app


app = create_app()
