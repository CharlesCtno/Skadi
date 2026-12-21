<!-- Généré par `base build routing-index`. Ne pas éditer: régénéré depuis les AGENT.md/SKILL.md. -->

# Data pipeline agent — process disponibles

**Quand utiliser cet agent**: When the work touches data flow: Strava or Komoot sync, Google Sheet columns, GPX to GeoJSON conversion, GitHub Actions workflows, Notion cache, the Strava 64-bit id change, or the phone tracking (live/, adventure_live_dispatch.py, Automate and HTTP Shortcuts).

Choisissez le process dont le «Quand l'utiliser» couvre la demande. Respectez «Éviter si».

## Process

### Phone tracking (adventure mode) — [`phone-tracking`](skills/processes/phone-tracking/SKILL.md)
**Quand l'utiliser**: When the work is about the live adventure: Automate or HTTP Shortcuts on the phone, offline location buffer, live/activeTrip.json, adventure_live_dispatch.py, admin/enrich.html, a long multi-week tracker. — offline location buffer for the phone — track a long adventure live — the GPS points are not reaching the site — enrich a point with a note and a photo
**Éviter si**: style the live banner on the map (use modify-site)

### Sync an activity — [`sync-activity`](skills/processes/sync-activity/SKILL.md)
**Quand l'utiliser**: When a new activity must appear on the map, or the sync, the sheet or the GeoJSON files look wrong. — sync my last Strava activity — the GPX was not converted to GeoJSON — a new column in the Google Sheet — handle the Strava id_str change
**Éviter si**: change how the map displays tracks (use modify-site)
