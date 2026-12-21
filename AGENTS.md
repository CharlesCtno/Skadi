# Skadi
BASE: 2.0.

Skadi is a personal mountain adventure journal: a static site (index.html, script.js, style.css) with a Mapbox map, fed by a Google Sheet and Strava through GitHub Actions. Read docs/VISION.md for the product, README.md for setup, TODO.md for what is done and what is left.

## Agent catalogue

Routing is declared in the frontmatter of each process `SKILL.md`. The map is [.ai/routing/index.md](.ai/routing/index.md); regenerate it with `node .ai/base.mjs build routing-index --write --root .` after adding or removing a process. Route a request with `node .ai/base.mjs route "<request>" --root .`.

| Agent | Use for | Owns |
|---|---|---|
| [agent-site](.ai/agents/agent-site/AGENT.md) | the static website: map, markers, tracks, popups, Skadi chat, filters, UI | `index.html`, `script.js`, `style.css`, `vendor/`, `admin/` |
| [agent-data-pipeline](.ai/agents/agent-data-pipeline/AGENT.md) | Strava and Sheet sync, GPX to GeoJSON, workflows, phone tracking | `scripts/`, `.github/workflows/`, `data/`, `live/`, `docs/` |
| [assistant-projet](.ai/agents/assistant-projet/AGENT.md) | TODO.md, docs/VISION.md, roadmap, milestones | `TODO.md`, `docs/VISION.md`, `README.md`, `docs/WRITING_GUIDE.md` |
| [concierge-base](.ai/agents/concierge-base/AGENT.md) | welcome, help, fallback | nothing |

## Keyword to agent routing

| Keywords | Agent |
|---|---|
| map, marker, track, popup, chat, filter, legend, style, button, UI, translation, elevation plot | agent-site |
| Strava, Komoot, sync, sheet, GPX, GeoJSON, workflow, Action, Notion cache, id_str | agent-data-pipeline |
| phone, GPS, Automate, offline buffer, live, adventure, tracker, enrich | agent-data-pipeline (display on the map: agent-site) |
| todo, done, roadmap, vision, milestone, what is left, next | assistant-projet |
| help, hello, what is this | concierge-base |

## Repo-wide rules (all agents, all conversations)

Copied from LPAC-BASE. They add to the rules below and do not weaken them.

### Typography
Never use the em dash (U+2014) in chat replies or in any document. Prefer a hyphen, a colon, commas or parentheses.

### Answer confidence
A chat reply that states a fact ends with one line, `Confidence: N. <one sentence>`, N from 1 to 5. The line stays in the chat and is not written into files. Scale: [.ai/skills/answer-confidence/SKILL.md](.ai/skills/answer-confidence/SKILL.md).

### Choices
Present choices as numbered options (1, 2, 3 or A, B, C) so the user can answer by index. No unnumbered bullets for a decision.

### Data
Never move, overwrite or delete data or files without an explicit request. When unsure where something belongs, mark it `[A PLACER: reason]` and leave it in place.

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
3. If it changes the product, update the roadmap table in docs/VISION.md and README.md.

### Sync an activity from Strava
Use when: a new activity must appear on the map.

1. Run the strava_sync workflow in .github/workflows.
2. Check that the GPX was converted to data/processed or data/bike/processed.
3. Check the new row in the Google Sheet.

### Write a journal entry
Use when: a summit or a bike étape needs a story.

1. Read "docs/WRITING_GUIDE.md".
2. Write the text in Notion, or in column T for a short one.
