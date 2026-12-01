"""Provider interface for future metocean data integrations.

No concrete upstream clients are implemented in this package yet.
"""

from __future__ import annotations

from datetime import datetime
from typing import Protocol, runtime_checkable

from pydantic import BaseModel, Field

from open_metocean_api.domain.models.metocean import Coordinates, TimeSeries


class ProviderMetadata(BaseModel):
    """Identity and capability description for a provider implementation."""

    provider_id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    capabilities: list[str] = Field(default_factory=list)
    description: str | None = None


@runtime_checkable
class MetoceanProvider(Protocol):
    """Port that future provider adapters must satisfy."""

    @property
    def metadata(self) -> ProviderMetadata:
        """Return stable provider identity and capabilities."""
        ...

    def get_series(
        self,
        location: Coordinates,
        *,
        start: datetime,
        end: datetime,
        variable_code: str,
    ) -> TimeSeries:
        """Retrieve a canonical time series for a point and window.

        Implementations must:

        - keep provider-native formats inside the adapter
        - preserve provenance
        - keep units explicit
        - leave missing values as None
        - mark synthetic fixtures with provenance.is_synthetic=True
        """
        ...
