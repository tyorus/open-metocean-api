"""Resumable download of the final EOT20 SEANOE zip (DOI 10.17882/79489)."""

from __future__ import annotations

import hashlib
import sys
import time
from pathlib import Path

import httpx

from open_metocean_api.adapters.eot20.constants import EOT20_DOWNLOAD_URL

DEST = Path("data/eot20/raw/85762.zip")
CHUNK = 1024 * 1024
MAX_ATTEMPTS = 300
RETRY_SLEEP_SECONDS = 5.0
# Expected size from SEANOE Content-Length observed during prior attempts (~2.16 GiB).
EXPECTED_MIN_BYTES = 2_000_000_000


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            block = fh.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    DEST.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading {EOT20_DOWNLOAD_URL}")
    timeout = httpx.Timeout(60.0, read=300.0)

    for attempt in range(1, MAX_ATTEMPTS + 1):
        existing = DEST.stat().st_size if DEST.exists() else 0
        headers = {"Range": f"bytes={existing}-"} if existing else {}
        print(f"Attempt {attempt}/{MAX_ATTEMPTS}; resume from byte {existing}")
        try:
            with (
                httpx.Client(timeout=timeout, follow_redirects=True) as client,
                client.stream("GET", EOT20_DOWNLOAD_URL, headers=headers) as response,
            ):
                if response.status_code not in (200, 206):
                    print(f"HTTP {response.status_code}", file=sys.stderr)
                    if response.status_code in (429, 503):
                        # Server throttling/unavailable: back off politely
                        # instead of hammering (honor Retry-After if sent).
                        retry_after = response.headers.get("Retry-After", "")
                        delay = float(retry_after) if retry_after.isdigit() else 120.0
                        print(f"Backing off {delay:.0f}s before retry")
                        time.sleep(max(delay, 60.0))
                    else:
                        time.sleep(RETRY_SLEEP_SECONDS)
                    continue
                mode = "ab" if response.status_code == 206 else "wb"
                if response.status_code == 200 and existing:
                    print("Server ignored Range; restarting full download")
                    existing = 0
                written = existing
                with DEST.open(mode) as fh:
                    for chunk in response.iter_bytes(CHUNK):
                        fh.write(chunk)
                        written += len(chunk)
                        if written % (16 * CHUNK) < CHUNK:
                            print(f"\rbytes={written}", end="", flush=True)
                print()
        except (httpx.HTTPError, OSError) as exc:
            print(f"\nTransient download error: {exc}", file=sys.stderr)
            time.sleep(RETRY_SLEEP_SECONDS)
            continue

        size = DEST.stat().st_size
        if size >= EXPECTED_MIN_BYTES:
            digest = _sha256(DEST)
            sidecar = DEST.with_suffix(DEST.suffix + ".sha256")
            sidecar.write_text(f"{digest}  {DEST.name}\n", encoding="utf-8")
            print(f"Complete: {DEST} ({size} bytes)")
            print(f"SHA256: {digest}")
            return 0
        print(
            f"Incomplete after attempt ({size} bytes < {EXPECTED_MIN_BYTES}); retrying...",
            file=sys.stderr,
        )
        time.sleep(RETRY_SLEEP_SECONDS)

    print("Download failed after retries", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
