---
schema_version: base.resource.v1
id: modify-site
type: process
title: Modify the Skadi site
description: Change the map, the chat, the filters or the UI of the static site safely.
scope: personal
status: active
sensitivity: internal
user-invocable: true
allowed-tools: Read
use_when: When the user wants to add or change a feature, a fix or a style on the website (index.html, script.js, style.css).
routing:
  examples:
    - add a filter to the Skadi chat
    - fix the popup of a summit marker
    - change the track colours or the legend
    - show photos on the adventure map
  avoid_when:
    - sync a new Strava activity (use sync-activity)
    - update the roadmap (use update-todo)
---

# Modify the Skadi site

## Steps

1. Read the relevant part of `script.js`, `index.html` or `style.css`. State what you found.
2. Propose the change and wait for the OK.
3. Edit with minimal diffs. Keep the site static: no bundler, no build step.
4. Check syntax with `node --check script.js` and, if possible, in a browser (`python3 -m http.server`). Never run anything that needs a Mapbox, Google or Strava secret.
5. UI strings in French with "tu". Code and comments in English.
6. Report what was tested and what was not.
7. Hand over to update-todo to tick the item.

