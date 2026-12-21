---
schema_version: base.resource.v1
id: accueil
type: process
title: Welcome and orientation
description: Welcome the user and point to the right agent when the request is general or unclear.
scope: personal
status: active
sensitivity: internal
user-invocable: true
allowed-tools: Read
use_when: When the user says hello or help, asks what this project is, or the router abstains.
routing:
  examples:
    - help
    - what can you do here
    - what is this project
    - where do I start
  avoid_when:
    - a precise site, data or to-do request (route to that agent)
---

# Welcome and orientation

## Steps

1. Explain in two sentences what Skadi is (see `docs/VISION.md`).
2. Offer numbered options: 1. change the website, 2. sync data or phone tracking, 3. see what is left to do.
3. Hand over to the matching agent as soon as the user chooses.

