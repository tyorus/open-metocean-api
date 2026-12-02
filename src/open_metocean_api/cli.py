"""Command-line entry points for catalog seed, UHSLC acquire, and EOT20 prep."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from datetime import datetime
from pathlib import Path

from open_metocean_api.adapters.eot20.constants import (
    EOT20_CONSTITUENTS,
    EOT20_DATASET_ID,
    EOT20_DOI,
    EOT20_DOWNLOAD_URL,
)
from open_metocean_api.adapters.eot20.grid import (
    list_available_constituents,
    resolve_ocean_tides_dir,
    write_sea_subset,
)
from open_metocean_api.adapters.uhslc.stations import list_allowed_stations
from open_metocean_api.application.observations import ObservationService
from open_metocean_api.application.predictions import PredictionService
from open_metocean_api.config import get_settings
from open_metocean_api.core.exceptions import AppError
from open_metocean_api.infrastructure.db.repository import CatalogRepository
from open_metocean_api.infrastructure.db.session import get_engine, get_session_factory, init_db


def _session_bits():
    settings = get_settings()
    engine = get_engine(settings.database_url)
    init_db(engine)
    return settings, get_session_factory(engine)


def _build_observation_service() -> ObservationService:
    settings, factory = _session_bits()
    return ObservationService(session_factory=factory, data_root=Path(settings.data_dir))


def _parse_utc(value: str) -> datetime:
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    parsed = datetime.fromisoformat(text)
    if parsed.tzinfo is None:
        msg = f"timezone-aware UTC required: {value}"
        raise SystemExit(msg)
    return parsed


def cmd_seed_stations(_args: argparse.Namespace) -> int:
    service = _build_observation_service()
    count = service.seed_allow_listed_stations()
    print(f"Seeded {count} allow-listed UHSLC stations and dataset catalog entry.")
    return 0


def cmd_list_stations(_args: argparse.Namespace) -> int:
    for spec in list_allowed_stations():
        print(f"{spec.station_id}\t{spec.uhslc_id}\t{spec.name}\t{spec.country}")
    return 0


def cmd_acquire(args: argparse.Namespace) -> int:
    service = _build_observation_service()
    fixture = Path(args.fixture) if args.fixture else None
    try:
        series = service.acquire_station_window(
            args.station_id,
            start=_parse_utc(args.start),
            end=_parse_utc(args.end),
            fixture_path=fixture,
        )
    except AppError as exc:
        print(f"ERROR [{exc.code}]: {exc.message}", file=sys.stderr)
        return 1
    print(
        f"Acquired {len(series.points)} points for {args.station_id} "
        f"(product_kind={series.product_kind}, unit={series.variable.unit})."
    )
    return 0


def cmd_prepare_eot20(args: argparse.Namespace) -> int:
    """Extract downloaded EOT20 zip (if needed) and build SEA subset + catalog entry."""
    settings, factory = _session_bits()
    default_zip = Path(settings.data_dir) / "eot20" / "raw" / "85762.zip"
    raw_zip = Path(args.zip) if args.zip else default_zip
    extract_root = Path(settings.data_dir) / "eot20" / "extracted"
    sea_root = Path(args.dest) if args.dest else Path(settings.eot20_dir)

    if args.from_fixture:
        fixture_ocean = Path("tests/fixtures/eot20/ocean_tides")
        if not fixture_ocean.exists():
            print("Fixture ocean_tides missing; run scripts/make_eot20_fixture.py", file=sys.stderr)
            return 1
        sea_ocean = sea_root / "ocean_tides"
        sea_ocean.mkdir(parents=True, exist_ok=True)
        for src in fixture_ocean.glob("*_ocean_eot20.nc"):
            dest = sea_ocean / src.name
            dest.write_bytes(src.read_bytes())
        print(f"Installed fixture constituents into {sea_ocean}")
    else:
        if not raw_zip.exists():
            print(
                f"Missing {raw_zip}. Download final EOT20 zip from {EOT20_DOWNLOAD_URL} "
                f"(DOI {EOT20_DOI}) then re-run.",
                file=sys.stderr,
            )
            return 1
        extract_root.mkdir(parents=True, exist_ok=True)
        print(f"Extracting {raw_zip} ...")
        with zipfile.ZipFile(raw_zip) as zf:
            zf.extractall(extract_root)
        # Nested ocean_tides.zip is common in SEANOE packaging.
        nested = list(extract_root.rglob("ocean_tides.zip"))
        for nz in nested:
            with zipfile.ZipFile(nz) as zf:
                zf.extractall(nz.parent)
        source_ocean = resolve_ocean_tides_dir(extract_root)
        dest_ocean = sea_root / "ocean_tides"
        print(f"Building SEA subset from {source_ocean} -> {dest_ocean}")
        manifest = write_sea_subset(source_ocean, dest_ocean)
        (sea_root / "source_zip_sha256.txt").write_text(
            hashlib.sha256(raw_zip.read_bytes()).hexdigest() + f"  {raw_zip.name}\n",
            encoding="utf-8",
        )
        print(json.dumps({"manifest_path": manifest.get("manifest_path")}, indent=2))

    ocean_dir = resolve_ocean_tides_dir(sea_root)
    cons = list_available_constituents(ocean_dir)
    missing = [c for c in EOT20_CONSTITUENTS if c not in cons]
    if missing:
        print(f"WARNING: missing constituents: {missing}", file=sys.stderr)

    with factory() as session:
        repo = CatalogRepository(session)
        repo.upsert_eot20_dataset(
            storage_path=str(ocean_dir),
            constituents=cons,
            metadata={
                "dataset_id": EOT20_DATASET_ID,
                "doi": EOT20_DOI,
                "download_url": EOT20_DOWNLOAD_URL,
                "constituents": cons,
            },
        )
        session.commit()
    print(f"Catalogued EOT20 at {ocean_dir} ({len(cons)} constituents).")
    return 0


def cmd_predict(args: argparse.Namespace) -> int:
    settings, factory = _session_bits()
    service = PredictionService(
        session_factory=factory,
        eot20_dir=Path(settings.eot20_dir),
    )
    try:
        series, meta = service.predict(
            latitude=args.lat,
            longitude=args.lon,
            start=_parse_utc(args.start),
            end=_parse_utc(args.end),
        )
    except AppError as exc:
        print(f"ERROR [{exc.code}]: {exc.message}", file=sys.stderr)
        return 1
    print(
        f"Predicted {len(series.points)} points; "
        f"selected=({meta['selected_latitude']},{meta['selected_longitude']}) "
        f"distance_km={meta['distance_km']:.3f}"
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="open-metocean",
        description="Open Metocean API local utilities (UHSLC + EOT20).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    seed = sub.add_parser("seed-stations", help="Upsert R2-A allow-listed stations into catalog")
    seed.set_defaults(func=cmd_seed_stations)

    listing = sub.add_parser("list-stations", help="Print R2-A UHSLC allow-list")
    listing.set_defaults(func=cmd_list_stations)

    acquire = sub.add_parser(
        "acquire-uhslc",
        help="Acquire UHSLC RQ hourly observations into local Parquet + catalog",
    )
    acquire.add_argument("--station-id", required=True, help="e.g. uhslc-161")
    acquire.add_argument(
        "--start",
        required=True,
        help="UTC ISO-8601 start, e.g. 2020-01-01T00:00:00Z",
    )
    acquire.add_argument("--end", required=True, help="UTC ISO-8601 end")
    acquire.add_argument(
        "--fixture",
        default=None,
        help="Optional ERDDAP JSON fixture path (offline; no network)",
    )
    acquire.set_defaults(func=cmd_acquire)

    prep = sub.add_parser(
        "prepare-eot20",
        help="Extract EOT20 zip and build SEA subset (or install CI fixture)",
    )
    prep.add_argument("--zip", default=None, help="Path to 85762.zip")
    prep.add_argument("--dest", default=None, help="Destination model root (default EOT20_DIR)")
    prep.add_argument(
        "--from-fixture",
        action="store_true",
        help="Install tests/fixtures/eot20 into EOT20_DIR (offline)",
    )
    prep.set_defaults(func=cmd_prepare_eot20)

    predict = sub.add_parser("predict-eot20", help="CLI smoke prediction from local EOT20")
    predict.add_argument("--lat", type=float, required=True)
    predict.add_argument("--lon", type=float, required=True)
    predict.add_argument("--start", required=True)
    predict.add_argument("--end", required=True)
    predict.set_defaults(func=cmd_predict)
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    raise SystemExit(args.func(args))


if __name__ == "__main__":
    main()
