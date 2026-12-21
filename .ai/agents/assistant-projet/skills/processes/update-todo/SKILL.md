---
schema_version: base.resource.v1
id: update-todo
type: process
title: Update the to-do list
description: Keep TODO.md, the roadmap tables and the journal in step with the work done.
scope: personal
status: active
sensitivity: internal
user-invocable: true
allowed-tools: Read
use_when: When a task is started, finished or dropped, or the user asks what is left to do.
routing:
  examples:
    - what is left to do on Skadi
    - tick the elevation plot as done
    - add a task to the to-do list
    - where are we on the phone tracking
  avoid_when:
    - implement the task itself (use agent-site or agent-data-pipeline)
---

# Update the to-do list

## Steps

1. Read `TODO.md`. Summarise the section concerned.
2. Propose the change: tick `- [x]` with the date `(YYYY-MM-DD)`, add, move or drop an item.
3. If the change affects the product, also update the roadmap tables in `docs/VISION.md` and `README.md`.
4. Offer the next item. Phone tracking is the next big part of the work.
5. After a long session, write a note in `.ai/journal/YYYY-MM-DD_topic.md`.

