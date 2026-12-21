#!/usr/bin/env python3
"""
Backfill elevation into existing GeoJSON files (data/processed/<name>.geojson).

For each Sommets row whose GPX file (column N) matches --gpx-name, take the Strava or
Komoot URL (column P), re-download the track with altitude, rebuild data/raw/<name>.gpx
and re-run the GPX -> GeoJSON converter (which now keeps elevation as 3rd coordinate).

Safety: the freshly downloaded track must start close to the existing GeoJSON and have a
similar length, otherwise the file is left untouched (override with --force).

Usage:
  python scripts/backfill_elevation.py --gpx-name Bishorn
  python scripts/backfill_elevation.py --gpx-name all        # every row with a Strava/Komoot URL
  python scripts/backfill_elevation.py --gpx-name Bishorn --dry-run
"""
import argparse
import json
import re
import time
import unicodedata
from pathlib import Path
from typing import List, Optional, Tuple

import gpxpy

from convert_gpx import convert_one
from strava_sync import (
    SHEET_TAB_SOMMETS,
    SUMMITS_RAW_DIR,
    _optional_env,
    _parse_komoot_tour_id,
    _required_env,
    build_sheets_service,
    download_gpx_with_fallback,
    download_komoot_gpx,
    extract_komoot_share_token,
    get_strava_access_token,
)

PROCESSED_DIR = Path("data/processed")
COL_N_GPX = 13  # N: GPX File
COL_P_URL = 15  # P: Strava / Komoot URL
MAX_START_DRIFT_M = 300.0
MAX_LENGTH_RATIO = 0.15


def _key(name: str) -> str:
    """Comparable form of a GPX basename (no extension, NFC, spaces == underscores)."""
    base = re.sub(r"\.(gpx|geojson)$", "", (name or "").strip(), flags=re.IGNORECASE)
    return unicodedata.normalize("NFC", base).replace(" ", "_")


def _cell(row: List[str], idx: int) -> str:
    return row[idx].strip() if len(row) > idx else ""


def _haversine_m(a: Tuple[float, float], b: Tuple[float, float]) -> float:
    from math import asin, cos, radians, sin, sqrt

    dlat, dlon = radians(b[0] - a[0]), radians(b[1] - a[1])
    h = sin(dlat / 2) ** 2 + cos(radians(a[0])) * cos(radians(b[0])) * sin(dlon / 2) ** 2
    return 2 * 6371000 * asin(min(1.0, sqrt(h)))


def _length_m(points: List[Tuple[float, float]]) -> float:
    return sum(_haversine_m(points[i - 1], points[i]) for i in range(1, len(points)))


def _existing_points(geojson_path: Path) -> List[Tuple[float, float]]:
    data = json.loads(geojson_path.read_text(encoding="utf-8"))
    pts: List[Tuple[float, float]] = []
    for feat in data.get("features", []):
        geom = feat.get("geometry") or {}
        if geom.get("type") == "LineString":
            pts += [(c[1], c[0]) for c in geom["coordinates"]]
    return pts


def _new_points(gpx_bytes: bytes) -> Tuple[List[Tuple[float, float]], int]:
    gpx = gpxpy.parse(gpx_bytes.decode("utf-8"))
    pts, with_ele = [], 0
    for trk in gpx.tracks:
        for seg in trk.segments:
            for p in seg.points:
                pts.append((p.latitude, p.longitude))
                with_ele += p.elevation is not None
    return pts, with_ele


def _find_geojson(key: str) -> Optional[Path]:
    for path in PROCESSED_DIR.glob("*.geojson"):
        if _key(path.stem) == key:
            return path
    return None


def _download(url: str, access_token: Optional[str]) -> bytes:
    m = re.search(r"strava\.com/activities/(\d+)", url, re.IGNORECASE)
    if m:
        return download_gpx_with_fallback(access_token, int(m.group(1)))
    tour_id = _parse_komoot_tour_id(url)
    if tour_id:
        return download_komoot_gpx(tour_id, share_token=extract_komoot_share_token(url))
    raise ValueError(f"Not a Strava/Komoot URL: {url!r}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Backfill elevation into GeoJSON files.")
    parser.add_argument("--gpx-name", required=True, help='GPX basename (e.g. "Bishorn") or "all".')
    parser.add_argument("--dry-run", action="store_true", help="Check only, write nothing.")
    parser.add_argument("--force", action="store_true", help="Skip the start/length sanity check.")
    args = parser.parse_args()
    target = args.gpx_name.strip()
    do_all = target.lower() == "all"
    want = None if do_all else _key(target)

    sheets = build_sheets_service(_optional_env("GOOGLE_SERVICE_ACCOUNT_JSON"))
    rows = sheets.spreadsheets().values().get(
        spreadsheetId=_required_env("GOOGLE_SHEETS_SPREADSHEET_ID"),
        range=f"{SHEET_TAB_SOMMETS}!A:S",
    ).execute().get("values", [])

    # basename key -> activity URL (first row that has both).
    todo = {}
    for row in rows:
        gpx, url = _cell(row, COL_N_GPX), _cell(row, COL_P_URL)
        if not gpx or not url:
            continue
        k = _key(gpx)
        if (do_all or k == want) and k not in todo:
            todo[k] = url
    if not todo:
        raise SystemExit(f'No sheet row with GPX "{target}" and a Strava/Komoot URL in column P.')

    access_token = None
    if any("strava.com" in u.lower() for u in todo.values()):
        access_token = get_strava_access_token(
            _required_env("STRAVA_CLIENT_ID"),
            _required_env("STRAVA_CLIENT_SECRET"),
            _required_env("STRAVA_REFRESH_TOKEN"),
        )

    done = skipped = 0
    for k, url in todo.items():
        geojson_path = _find_geojson(k)
        if geojson_path is None:
            print(f"[skip] {k}: no data/processed/*.geojson with this name")
            skipped += 1
            continue
        old_pts = _existing_points(geojson_path)
        try:
            gpx_bytes = _download(url, access_token)
            new_pts, with_ele = _new_points(gpx_bytes)
        except Exception as exc:  # network, 404, parse: report and move on
            print(f"[skip] {k}: download failed ({exc})")
            skipped += 1
            continue
        if not new_pts or with_ele < 0.5 * len(new_pts):
            print(f"[skip] {k}: downloaded track has no usable elevation ({with_ele}/{len(new_pts)} points)")
            skipped += 1
            continue

        drift = _haversine_m(old_pts[0], new_pts[0]) if old_pts else 0.0
        old_len, new_len = _length_m(old_pts), _length_m(new_pts)
        ratio = abs(new_len - old_len) / old_len if old_len else 0.0
        print(f"[check] {k}: start drift {drift:.0f} m, length {old_len/1000:.1f} -> {new_len/1000:.1f} km ({ratio:.0%})")
        if not args.force and (drift > MAX_START_DRIFT_M or ratio > MAX_LENGTH_RATIO):
            print(f"[skip] {k}: new track differs from the existing GeoJSON (use --force to override)")
            skipped += 1
            continue
        if args.dry_run:
            print(f"[dry-run] {k}: would rewrite {geojson_path} with elevation")
            continue

        raw_path = SUMMITS_RAW_DIR / f"{geojson_path.stem}.gpx"
        raw_path.parent.mkdir(parents=True, exist_ok=True)
        raw_path.write_bytes(gpx_bytes)
        convert_one(raw_path, geojson_path)
        done += 1
        time.sleep(1)  # be gentle with the Strava rate limit

    print(f"Done: {done} updated, {skipped} skipped.")


if __name__ == "__main__":
    main()
