"""Explicit UHSLC station allow-list for R2-A (Indonesia / SEA focus).

Station identifiers use the canonical form ``uhslc-{uhslc_id}``.
IDs were verified against UHSLC station pages / JASL tables (R1, 2026-12-02).
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class UhslcStationSpec:
    """Curated station metadata used before/alongside catalog persistence."""

    station_id: str
    uhslc_id: int
    name: str
    country: str
    latitude: float
    longitude: float
    gloss_id: int | None = None
    notes: str | None = None


# R2-A allow-list only — do not auto-ingest the full UHSLC network.
ALLOWED_UHSLC_STATIONS: dict[str, UhslcStationSpec] = {
    "uhslc-161": UhslcStationSpec(
        station_id="uhslc-161",
        uhslc_id=161,
        name="Jakarta",
        country="Indonesia",
        latitude=-6.117,
        longitude=106.850,
    ),
    "uhslc-160": UhslcStationSpec(
        station_id="uhslc-160",
        uhslc_id=160,
        name="Surabaya",
        country="Indonesia",
        latitude=-7.2083,
        longitude=112.725,
        gloss_id=292,
    ),
    "uhslc-163": UhslcStationSpec(
        station_id="uhslc-163",
        uhslc_id=163,
        name="Benoa",
        country="Indonesia",
        latitude=-8.74643,
        longitude=115.2099,
        gloss_id=49,
    ),
    "uhslc-162": UhslcStationSpec(
        station_id="uhslc-162",
        uhslc_id=162,
        name="Cilacap",
        country="Indonesia",
        latitude=-7.7517,
        longitude=109.0167,
        gloss_id=291,
    ),
    "uhslc-327": UhslcStationSpec(
        station_id="uhslc-327",
        uhslc_id=327,
        name="Keppel Harbour",
        country="Singapore",
        latitude=1.2633,
        longitude=103.8217,
        gloss_id=44,
        notes="Singapore Keppel Harbour (verified UHSLC ID 327).",
    ),
    "uhslc-699": UhslcStationSpec(
        station_id="uhslc-699",
        uhslc_id=699,
        name="Tanjong Pagar",
        country="Singapore",
        latitude=1.2617,
        longitude=103.8533,
        gloss_id=44,
        notes="Singapore Tanjong Pagar (verified UHSLC ID 699).",
    ),
}


def list_allowed_stations() -> list[UhslcStationSpec]:
    """Return allow-listed stations in stable station_id order."""
    return [ALLOWED_UHSLC_STATIONS[key] for key in sorted(ALLOWED_UHSLC_STATIONS)]


def get_allowed_station(station_id: str) -> UhslcStationSpec | None:
    """Lookup an allow-listed station by canonical station_id."""
    return ALLOWED_UHSLC_STATIONS.get(station_id)
