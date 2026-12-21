<!-- Généré par `base build routing-index`. Ne pas éditer: régénéré depuis les AGENT.md/SKILL.md. -->

# Site agent — process disponibles

**Quand utiliser cet agent**: When the work touches the website itself: map, markers, tracks, popups, the Skadi chat, filters, legend, journal panel, styling, or the live adventure display on the map.

Choisissez le process dont le «Quand l'utiliser» couvre la demande. Respectez «Éviter si».

## Process

### Modify the Skadi site — [`modify-site`](skills/processes/modify-site/SKILL.md)
**Quand l'utiliser**: When the user wants to add or change a feature, a fix or a style on the website (index.html, script.js, style.css). — add a filter to the Skadi chat — fix the popup of a summit marker — change the track colours or the legend — show photos on the adventure map
**Éviter si**: sync a new Strava activity (use sync-activity) — update the roadmap (use update-todo)
