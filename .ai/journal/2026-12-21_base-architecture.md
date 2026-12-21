# 2026-12-21 BASE architecture

Branch: `add-base-architecture` (not pushed, not merged).

## Created

- `base init` (framework at /Users/charlescantenot/base): `.ai/base.mjs`, `.ai/tools.md`, `base.config.json`, `CLAUDE.md`, `BASE_BOOTSTRAP.md`, `.cursor/rules/assistant.mdc`. Its placeholder agent `skadi-reclone` was removed (decision 1a).
- Agents under `.ai/agents/`: `agent-site`, `agent-data-pipeline`, `assistant-projet`, `concierge-base`, each with one process (`modify-site`, `sync-activity` and `phone-tracking`, `update-todo`, `accueil`). The adventure admin page and phone scripts are folded into agent-site and agent-data-pipeline (decision 2a).
- `.ai/skills/answer-confidence/SKILL.md` copied from LPAC-BASE.
- Routing index generated with `build routing-index`. `base validate` passes (31 resources).
- AGENTS.md extended: agent catalogue, keyword routing table, four repo-wide rules (no em dash, answer confidence, numbered choices, data safety). The original Skadi rules are unchanged.
- `.cursor/rules/assistant.mdc` rewritten to point to AGENTS.md, as in LPAC-BASE.
- Earlier on this branch: chat renamed to Skadi, project filter in the chat, AGENTS.md and TODO.md.

## Routing tests

1. "add a project filter to the chat" -> agent-site / modify-site
2. "the GPS points from my phone are not reaching the site, offline buffer" -> agent-data-pipeline / phone-tracking
3. "what is left to do, tick the elevation plot as done" -> assistant-projet / update-todo

## Left open

- Phone tracking is the next big part of the work (see TODO.md).
- `base build bootstrap --write` would regenerate `assistant.mdc` and `CLAUDE.md` and overwrite the Skadi wording in `assistant.mdc`. Do not run it without re-applying that edit.
- `base init` also registered this folder in `~/.config/base/config.json` (outside the repo). Renaming the folder to SKADI needs a re-registration.
- The project filter and chat rename were syntax-checked (`node --check`) but not tested in a browser.
- `.cursor/agents/` still holds two older agent files.

## Decisions needed

1. Rename the folder to SKADI after merging (suggested), or leave it.
2. Keep or remove `.cursor/agents/bob-implementer.md` and `verifier.md`.
