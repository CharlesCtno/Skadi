---
schema_version: base.resource.v1
id: sync-activity
type: process
title: Sync an activity
description: Bring a Strava or Komoot activity onto the map through the sync workflow.
scope: personal
status: active
sensitivity: internal
user-invocable: true
allowed-tools: Read
use_when: When a new activity must appear on the map, or the sync, the sheet or the GeoJSON files look wrong.
routing:
  examples:
    - sync my last Strava activity
    - the GPX was not converted to GeoJSON
    - a new column in the Google Sheet
    - handle the Strava id_str change
  avoid_when:
    - change how the map displays tracks (use modify-site)
---

# Sync an activity

## Steps

1. Read `scripts/strava_sync.py` and `.github/workflows/strava_sync.yml` for the part concerned.
2. Explain what the workflow will do. Triggering it needs the user's secrets in GitHub, so the user runs it. Never run a script that needs a token.
3. After the run, check that the GeoJSON exists in `data/processed/` or `data/bike/processed/` and that the sheet row is right.
4. Flag duplicates and odd file names as `[A PLACER: reason]`. Do not delete or rename files without an explicit request.
5. Strava ids: Python reads them as integers and is safe. After 2027-06-01 prefer `id_str`. Never parse ids in JavaScript.

