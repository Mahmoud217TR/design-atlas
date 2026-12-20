---
id: "avatar-fan-out"
title: "Avatar fan-out"
kind: "pattern"
summary: "Spread overlapping avatars for inspection."
tags: ["animation", "microinteraction"]
aliases: []
status: "mapped"
source_ids: ["S003", "S093"]
updated: "2026-12-20"
---

# Avatar fan-out

## What it does

Separate a stacked avatar group on deliberate interaction and restore it afterwards without losing access to each person.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S003](../sources/S003.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The inbox study presents grouped recipients as an inspection target. Keep every recipient discoverable and distinguish decorative avatar movement from revealing actual recipient identity.

Evidence: [S093](../sources/S093.md). These observations do not verify code, timing or production behavior.
