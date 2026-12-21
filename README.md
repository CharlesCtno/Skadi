# Skadi

A static web app for visualizing mountain activities (hikes, ski, trail running, mountaineering, bikepacking) on an interactive Leaflet map, using GeoJSON tracks and Google Sheet data. The UI and Skadi chatbot are in **French**. The stack is ready for **stories**: publish tracks, add Markdown under `journal/`, and readers get map + récit (summit slide-in panel or **immersive bike journal** with chapter-style navigation).

An **English UI toggle** is not planned as a requirement, only a possible long-term extra if the audience grows.

## Live Site

[https://charlesctno.github.io/Skadi](https://charlesctno.github.io/Skadi)

## Stack

- **Frontend:** Single-page HTML + vanilla JS (`index.html`, `script.js`), Leaflet map, no build step
- **Data:** Google Sheet (published CSV) as source of truth + GeoJSON track files
- **Pipeline:** Strava/Komoot manual sync → GitHub Actions → Google Sheet + GPX files → auto-converted to GeoJSON → **Deploy GitHub Pages** runs after a successful **Strava Sync (Manual)** (and after **Adventure Live Dispatch**), because commits made with the default `GITHUB_TOKEN` do not trigger `on: push` workflows
- **Hosting:** GitHub Pages
- **Basemap:** Mapbox **Outdoors** (`mapbox/outdoors-v12`) via Leaflet — set `MAPBOX_ACCESS_TOKEN` in `script.js` (create a token at [mapbox.com](https://www.mapbox.com/), restrict URLs to `https://charlesctno.github.io` and `http://localhost` for local dev)

## Data Flow

**Sommets tab** fetches the summits Google Sheet from a published CSV URL (see `SUMMITS_SHEET_CSV_URL` in `script.js`). Processing (columns C–O from row 4, inheritance, "à faire" rows, multi-GPX summits) runs in the browser in `processSheetToSummitsRows()`. No local script needed: edit Sheet → refresh site.

**Vélo / bikepacking tab** uses a **different** fixed layout: **columns A–J** (10 fields). See **`docs/BIKE_SHEET_SCHEMA.md`**. Decimals should use dots in the published CSV (e.g. `132.3`).

**Tracks:** For each row with a non-empty GPX File field, the app loads GeoJSON from `data/processed/` (summits, column N) or `data/bike/processed/` (bike, column F).

## CSV Column Schema (Sommets tab)

| Column | Field | Source |
|--------|-------|--------|
| C | Status (à faire / empty) | Manual, auto-cleared on Strava sync |
| D | Name | Strava activity title |
| E | Altitude | OpenStreetMap Nominatim (auto) |
| F | Summit Latitude | OpenStreetMap Nominatim (auto) |
| G | Summit Longitude | OpenStreetMap Nominatim (auto) |
| H | Season | Derived from activity date (auto, in French) |
| I | Type | Derived from Strava activity type (auto, in French) |
| J | Grade | Manual |
| K | Distance | Strava (auto) |
| L | Duration | Strava (auto, in hours) |
| M | Elevation Gain | Strava (auto) |
| N | GPX File | Derived from activity name (auto) |
| P | Strava / Komoot URL | Strava (auto) or manual |
| S | Photo URLs (pipe-separated) | Strava photos API (auto) |
| T | Journal | Manual inline text (shown in popup; `**bold**` renders as bold) or `journal/path.md` for a Markdown récit in the repo |

## Activity Types

| Strava type | Sheet value | Color |
|-------------|-------------|-------|
| Hike | Randonnée | green |
| BackcountrySki / Backcountry Ski | Ski | blue |
| TrailRun / Trail Run | Trail Running | #ffc99e |
| Other | blank | default |

## Skadi (chatbot)

- **Mode 1:** Filters by season, type, status, or activity name; single-word **keyword** search uses bold-derived keywords from column T (and `journal/` Markdown); multi-word queries can combine filters with keyword tokens.
- **Mode 2:** Recommends top 3 completed activities using distance, duration, elevation, cotation (T1–T6), and/or location; optional **keyword pre-filter** from the same journal keyword cache (built once per session in the background). When Mode 2 triggers, Skadi also enables a 3D map view (terrain + building extrusions) with mouse rotation (pitch clamped); touch rotation stays disabled.
- See `docs/VISION.md` for behavior details and roadmap.

## Adventure Mode (MVP)

Adventure mode now has an MVP "live trip" path for bikepacking:

- Public website reads JSON under `live/` and renders:
  - full-width adventure banner on bike tab
  - latest point marker
  - live polyline (white core + thin gray border)
- Live updates are written through GitHub Actions `workflow_dispatch`:
  - `.github/workflows/adventure_live_dispatch.yml`
  - `scripts/adventure_live_dispatch.py`
- Data contract:
  - `live/activeTrip.json`
  - `live/trips/<tripId>/points.json`
  - see `docs/ADVENTURE_MODE_LIVE_SCHEMA.md`
- Point enrichment admin page:
  - `admin/enrich.html` (session GitHub token + note/photo submit; loads `live/` JSON from site root so it works under `/admin/`)
  - dispatches `enrich_point` through the same workflow endpoint (base64 JPEG → Cloudinary → `secure_url` stored in `points.json`)
- Optional on **`add_point`**: workflow input `note` attaches a one-line caption to the new GPS point.
- Optional on **`enrich_point`**: workflow input `photo_url` (HTTPS) if the image was uploaded elsewhere (e.g. Cloudinary unsigned preset from the phone); see `docs/ADVENTURE_MODE_LIVE_SCHEMA.md`.

Documentation quick links:
- `docs/ADVENTURE_MODE_LIVE_SCHEMA.md` — live trip JSON contract (`activeTrip.json`, `points.json`) + enrichment (`note`, `photo`)
- `docs/ADVENTURE_MODE_AUTOMATE_LOOP.md` — Android Automate loop for posting points (offline buffering + flush)
- `docs/ADVENTURE_MODE_TASKER_MVP.md` — phone trigger request payloads for `workflow_dispatch` (start trip/day, add point, stop)
- `docs/BIKE_SHEET_SCHEMA.md` — bikepacking CSV A–J schema and how it maps into the bike tab

### Triggering from phone (current setup)

- Manual controls (HTTP Shortcuts):
  - Start Trip
  - Start Live Day
  - Stop Live Day
  - Stop Trip
- GPS point posting (Automate):
  - Add Point (auto location)
- Request templates + headers:
  - see `docs/ADVENTURE_MODE_TASKER_MVP.md`
  - see `docs/ADVENTURE_MODE_AUTOMATE_LOOP.md` (background loop + offline buffer)

### Next steps for Adventure Mode

- Merge phone UX into a single launcher (or fully Automate-based flow).
- Add automatic periodic/location-aware point posting while trip + live day are active.
- Expand enrichment model (`note`, `photo`) into multi-photo and richer journal snippets.
- Move from phone-side token usage to safer auth patterns over time.

### Security notes

- Use a fine-grained PAT scoped only to this repository: **Actions (write)** for phone shortcuts and for `admin/enrich.html` (it dispatches workflows only; photos go to **Cloudinary**, not the GitHub repo).
- **Contents (read/write)** is not required for the current enrichment flow; add it only if you use other automation that writes files via the Contents API.
- Prefer short-lived tokens and rotate regularly.
- If a token is exposed, revoke it immediately and create a new one (already done in current setup).

### Commit guardrails (post-migration)

- `.gitignore` blocks raw GPX and photo upload paths: `data/raw/`, `data/bike/raw/`, `journal/photos/`, `live/trips/*/photos/`.
- Optional pre-commit guard is available in `.pre-commit-config.yaml` and `scripts/check_blocked_assets.py`.
- To enable locally:
  - `pip install pre-commit`
  - `pre-commit install`
- The guard blocks staged files with forbidden patterns (`*.jpg`, `*.png`, `*.gpx`, etc.) and files larger than 10MB.

## Repository layout

| Place | Content |
|---|---|
| `index.html`, `script.js`, `style.css`, `favicon.ico`, `vendor/` | The static website (served from the repo root by GitHub Pages) |
| `admin/` | Mobile page to enrich live points |
| `data/`, `live/` | GeoJSON tracks and live trip data |
| `scripts/` | Python scripts used by the workflows, plus `environment.yml` |
| `.github/workflows/` | Strava sync, GPX conversion, live dispatch, Pages deploy |
| `docs/` | `VISION.md`, `WRITING_GUIDE.md`, schemas, `archive/` |
| `.ai/`, `AGENTS.md`, `CLAUDE.md`, `BASE_BOOTSTRAP.md`, `base.config.json` | BASE architecture: agents, routing, rules |
| `TODO.md` | What is done and what is left |
| `requirements.txt` | Python dependencies, read by the workflows from the root |

## Key Files

- `index.html` – Map container, tabs (Sommets / Bikepacking), Skadi chatbot, legend, photo lightbox, summits journal panel, **immersive bike journal** shell
- `script.js` – Map init, CSV parsing (summits + fixed A–J bike sheet), markers, track layers, **bike immersive journal** (navigation, track highlight, map fit), Skadi, photo lightbox, Markdown rendering (`marked`), keyword cache, adventure live banner/layers
- `style.css` – Layout and theme for map, popups, chatbot, legend, bike immersive journal
- Journals live in Notion (not in the repo); column T (summits) or column J (bike) holds the Notion link or short text
- `docs/BIKE_SHEET_SCHEMA.md` – Bike tab column layout (A–J)
- `docs/ADVENTURE_MODE_LIVE_SCHEMA.md` – Adventure live JSON schema (`activeTrip.json`, `points.json`)
- `docs/ADVENTURE_MODE_TASKER_MVP.md` – Phone trigger request templates for HTTP Shortcuts / Automate
- `docs/ADVENTURE_MODE_AUTOMATE_LOOP.md` – Automate background loop + offline buffer strategy
- `admin/enrich.html` – Mobile admin page (session token) to enrich points with note/photo; resolves `live/` paths from repo root
- `scripts/strava_sync.py` – Manual sync entrypoint for Strava or Komoot; `--source strava|komoot`, `--activity-ref "<exact Strava name or Komoot URL>"`, optional `--project "Name"` or `--project "Name #RRGGBB"`, and `--destination sommets|bikepacking` select source + sheet target; pushes GPX to `data/raw/` or `data/bike/raw/`. When set, project is written to bike column **G** or summits column **O** (when empty). A trailing hex (including `#`) is used as the `projectColors` track color; without a hex, new projects get placeholder `#E67E22`. Blank project leaves the sheet cell empty (map `defaultColor` / No Project). Bike destinations also join `bikeOnlyProjects`. For `source=komoot` on Sommets, all rows sharing the same tour URL in column `P` are updated; OSM altitude/coordinates use each row’s summit name in column `D`, and planned status (`à gravir` / `à faire`) in column `C` is cleared.
- `scripts/strava_backfill_photos.py` – One-time backfill of photo URLs into column S for existing activities
- `scripts/convert_gpx.py` – Converts GPX files to GeoJSON (run automatically via GitHub Actions)
- `scripts/adventure_live_dispatch.py` – Applies live trip actions (`start_trip`, `start_live_day`, `add_point`, `enrich_point`, `stop_live_day`, `stop_trip`)
- `scripts/test_sheet_sync.py` – Local test script to simulate a Strava sync without API calls
- `.github/workflows/strava_sync.yml` – Manual trigger: source (`strava` / `komoot`) + activity reference + optional **project** (`Name` or `Name #RRGGBB`) + destination (`sommets` / `bikepacking`); commits processed GeoJSON and any `script.js` color updates
- `.github/workflows/convert_gpx.yml` – Auto-triggered when GPX files are pushed to raw folders
- `.github/workflows/adventure_live_dispatch.yml` – Manual/API dispatch endpoint for phone-triggered live updates
- `.github/workflows/deploy-pages.yml` – Deploys site on push to `main`, manual dispatch, and after successful **Adventure Live Dispatch** or **Strava Sync (Manual)** runs (`workflow_run`)

## Conventions

- Project colors defined in `projectColors` in `script.js`; markers and bike tracks colored by Project, summit tracks by activity type. Manual sync can set color via `Name #RRGGBB`; name-only new projects get `#E67E22` until you change them. Blank project → No Project / `defaultColor`.
- Completed summits have a snow cap on their triangle marker; "à faire" summits have no snow cap
- Decimals must use dots in source data; no conversion happens in the frontend
- GPX filename convention: activity name with spaces replaced by underscores + `.gpx` (e.g. `Mont_Telliers.gpx`)
- Multi-summit activities use `&` as separator in the activity title (e.g. `Dent d'oche & Cornette de Bise`)
- All UI text is in French; code, variable names and documentation remain in English

## Roadmap

| Status | Feature |
|--------|---------|
| ✅ | Static map with Leaflet, summit + bike tabs |
| ✅ | Google Sheet as live data source (no local scripts) |
| ✅ | GitHub Actions GPX → GeoJSON conversion |
| ✅ | Manual sync via GitHub Actions trigger (Strava exact-name or Komoot URL) |
| ✅ | OpenStreetMap auto-fill for altitude and coordinates |
| ✅ | Season and activity type auto-filled in French |
| ✅ | Status auto-cleared on sync (à faire → completed) |
| ✅ | Strava photo integration with lightbox viewer |
| ✅ | Strava / Komoot link in popup |
| ✅ | Map legend (summits, projects, activity types) |
| ✅ | Completed summit markers with snow cap |
| ✅ | Trail Running activity type added |
| ✅ | Full UI in French |
| ✅ | Skadi chatbot: Mode 1 (filter) + Mode 2 (recommendation + location + cotation) |
| ✅ | Skadi Mode 2: 3D map (terrain + buildings) + mouse rotation |
| ✅ | Contact Charles flow via Google Form |
| ✅ | Journal column T: inline popup text + `journal/` Markdown récit (summits) |
| ✅ | **Journal keywords** (bold in T / Markdown) + Skadi Mode 1 & 2 |
| ✅ | **Immersive bike journal** (map + Markdown, étape nav, track selection) |
| ✅ | **Adventure Mode MVP**: live banner + latest point + live polyline + phone-trigger dispatch workflow |
| 🔜 (optional) | English UI toggle long-term only, not a milestone |

## Next steps

- **Stories:** Add Markdown under `journal/` and point the sheet at paths (column T summits, column J bike); align GPX filenames with GeoJSON basenames (`docs/BIKE_SHEET_SCHEMA.md`).
- **Skadi:** Refine keyword lists when real usage surfaces edge cases.
- **See `docs/VISION.md`** for narrative direction and optional future ideas (e.g. English UI).
