# Skadi
BASE: 2.0.

Skadi is a personal mountain adventure journal: a static site (index.html, script.js, style.css) with a Mapbox map, fed by a Google Sheet and Strava through GitHub Actions. Read VISION.md for the product, README.md for setup, TODO.md for what is done and what is left.

## Rules

### When editing the site
Keep the site static, with no build step. The UI text is in French and uses "tu"; code, variable names and documentation are in English.

### When adding or moving files
Do not move index.html, script.js, style.css, data/, live/ or admin/ without updating every path in the code and in .github/workflows. GitHub Pages serves them from the repo root.

### When adding photos or GPX files
Never commit them. The repo was cleaned with BFG. GPX files are converted to GeoJSON in data/.

### When adding journals, photos or other heavy content
Hosted outside GitHub: journals in Notion, photos on Cloudinary. The Google Sheet only holds their URLs. Do not recreate a journal/ folder or any media folder in the repo.

### When a task is finished
Update TODO.md: tick the item and add the date.

## Ways of working

### Update the to-do list
Use when: a feature is started, finished or dropped.

1. Open TODO.md.
2. Move the item to the right section and add the date.
3. If it changes the product, update the roadmap table in VISION.md and README.md.

### Sync an activity from Strava
Use when: a new activity must appear on the map.

1. Run the strava_sync workflow in .github/workflows.
2. Check that the GPX was converted to data/processed or data/bike/processed.
3. Check the new row in the Google Sheet.

### Write a journal entry
Use when: a summit or a bike étape needs a story.

1. Read "WRITING GUIDE.md".
2. Write the text in Notion, or in column T for a short one.
