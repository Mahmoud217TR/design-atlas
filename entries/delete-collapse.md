---
id: "delete-collapse"
title: "Collapsing deleted row"
kind: "pattern"
summary: "Remove a row while smoothly closing its gap."
tags: ["animation", "microinteraction"]
aliases: []
status: "mapped"
source_ids: ["S003"]
updated: "2026-12-20"
---

# Collapsing deleted row

## What it does

Coordinate the outgoing row and neighboring layout changes after the application accepts the action.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S003](../sources/S003.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.
