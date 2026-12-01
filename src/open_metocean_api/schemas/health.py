"""Health check response schemas."""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Liveness response for local development and future deployment probes.

    This does not verify external providers or databases.
    """

    status: str = Field(description="Service liveness indicator")
    version: str = Field(description="Application package version")
