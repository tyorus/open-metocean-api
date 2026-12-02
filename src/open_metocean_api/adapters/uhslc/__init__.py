"""UHSLC Research Quality observational adapter."""

from open_metocean_api.adapters.uhslc.client import UhslcErddapClient, UhslcUpstreamError
from open_metocean_api.adapters.uhslc.stations import (
    ALLOWED_UHSLC_STATIONS,
    UhslcStationSpec,
    get_allowed_station,
    list_allowed_stations,
)

__all__ = [
    "ALLOWED_UHSLC_STATIONS",
    "UhslcErddapClient",
    "UhslcStationSpec",
    "UhslcUpstreamError",
    "get_allowed_station",
    "list_allowed_stations",
]
