# Skadi – To do
Last review: 2026-12-21

Update this file whenever something is started or finished. Format: `- [ ]` to do, `- [x]` done (date).

## Next big part: phone tracking

Decided 2026-12-21: the phone tracking (live adventure mode) is the next big part of the work. It covers the offline location buffer, the long adventure tracker and the Polarsteps-like photo display below. Owner: `agent-data-pipeline` (process `phone-tracking`), with the map display handled by `agent-site`. Start from `docs/ADVENTURE_MODE_*.md` and `scripts/adventure_live_dispatch.py`.

## Now (the points to work on)

- [x] Project filtering in the chat: "Proxima", "4000", "14 2000" filter the map (2026-12-21, untested in a browser; see `findProjectInText` in script.js)
- [x] Chat renamed back from "Jenna" to "Skadi" (2026-12-21)
- [ ] Test the project filter in the browser on the summits tab, including a bare "4000" and "14 2000"
- [x] Elevation plot in the activity popup: 📈 button + static SVG profile; converter keeps `<ele>` as 3rd coordinate (2026-12-21). The button shows only for tracks that carry elevation
- [x] Backfill workflow written: `Backfill Elevation (Manual)` + `scripts/backfill_elevation.py` (2026-12-21)
- [ ] Elevation backfill skipped 27 summits (17 Komoot, 6 Strava, 3 other URLs, 1 no URL) and the Bikepacking tab: read the `[skip]` lines in the workflow log, then fix per case (Komoot share token, `--force` for merged Strava tracks, bike tab support)
- [ ] Run the backfill on Bishorn (dry run first), check the 📈 popup in the browser, then run it with `all` for the remaining summits. Bikepacking tab not covered yet
- [ ] (phone tracking) Offline location buffer: the phone side is described in docs/ADVENTURE_MODE_AUTOMATE_LOOP.md; check it is built and tested in Automate
- [ ] (phone tracking) Polarsteps-like photo display: photo thumbnails as markers, enriched points already have notes and photos (see Adventure Mode Phase 3 in docs/VISION.md)
- [ ] Write the journals in Notion (hosted outside GitHub, as planned in docs/VISION.md); the site reads them via the Notion API. Check that the existing `journal/*.md` texts, removed with the BFG cleanup, are re-created in Notion
- [ ] Français/English toggle button (optional in docs/VISION.md; needs every UI string pulled out of script.js and index.html)
- [ ] (phone tracking) Long adventure tracker: live mode for a multi-week trip (Adventure Mode MVP exists; see docs/ADVENTURE_MODE_*.md)

## BASE architecture

- [x] Apply the BASE architecture (`.ai/` folder, 4 agents, routing index, repo-wide rules) (2026-12-21, branch `add-base-architecture`, to merge)
- [x] Rename the local folder `Skadi-reclone` to `SKADI` (2026-12-21; BASE needed no re-registration, it only stores the framework path)
- [ ] Decide on the `.cursor/agents/` files (bob-implementer, verifier): keep or fold into BASE agents

## Strava

- [ ] Strava API change: after 2027-06-01 activity and athlete ids can be 64-bit. Python handles them. Optional: read `id_str` in scripts/strava_sync.py (`int(a["id"])` around line 1585). Never parse ids in JavaScript.

## Storage migration (from docs/VISION.md)

- [ ] Cloudinary for photos (only partly in scripts/adventure_live_dispatch.py and admin/enrich.html)
- [ ] Notion for journal narratives (scripts/build_notion_cache.py exists)
- [x] Git history cleanup with BFG (done: this repo is the re-clone)
- [ ] Remove GPX sources once GeoJSON conversion is confirmed

## Repo hygiene noticed on 2026-12-21

- [ ] data/bike/processed holds duplicate GeoJSON files, one with ":" and one with "_" in the name (Étape 1 to 7). Keep one set and check the sheet references.
- [ ] Duplicate "Rest(au)_day" and "Rest_au_day" files
- [ ] docs/archive/RECOVERED_AGENT_CHAT.txt is a recovery dump from the BFG re-clone (local only, gitignored); delete it once no longer needed
- [ ] scripts/__pycache__ should be in .gitignore

## Done (summary, from the roadmap in docs/VISION.md)

- [x] Map, summits and bike tabs, Google Sheet as data source
- [x] GPX to GeoJSON by GitHub Actions, Strava and Komoot sync
- [x] Photos with lightbox, legend, snow-cap markers
- [x] Skadi chatbot: filter mode, recommendation mode, 3D map, contact Charles
- [x] Journal keywords, immersive bike journal
- [x] Adventure Mode MVP: live banner, GPS polyline, phone triggers
