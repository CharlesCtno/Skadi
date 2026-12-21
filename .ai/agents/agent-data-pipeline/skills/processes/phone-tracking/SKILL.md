---
schema_version: base.resource.v1
id: phone-tracking
type: process
title: Phone tracking (adventure mode)
description: Build and test the live phone tracking: GPS loop, offline buffer, point enrichment, long adventures.
scope: personal
status: active
sensitivity: internal
user-invocable: true
allowed-tools: Read
use_when: When the work is about the live adventure: Automate or HTTP Shortcuts on the phone, offline location buffer, live/activeTrip.json, adventure_live_dispatch.py, admin/enrich.html, a long multi-week tracker.
routing:
  examples:
    - offline location buffer for the phone
    - track a long adventure live
    - the GPS points are not reaching the site
    - enrich a point with a note and a photo
  avoid_when:
    - style the live banner on the map (use modify-site)
---

# Phone tracking (adventure mode)

## Steps

1. Read `docs/ADVENTURE_MODE_AUTOMATE_LOOP.md`, `docs/ADVENTURE_MODE_LIVE_SCHEMA.md`, `docs/ADVENTURE_MODE_TASKER_MVP.md` and `scripts/adventure_live_dispatch.py`.
2. State what is built and what is only described.
3. Work in small steps: buffer on the phone, dispatch, schema in `live/`, display on the map (hand the display part to agent-site).
4. Photos go to Cloudinary, never to the repo. The GitHub token (PAT) is the user's secret: never ask for it, never write it into a file.
5. Test with a fake trip in `live/trips/`. Do not modify real trip data without an explicit request.

