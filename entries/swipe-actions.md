---
id: "swipe-actions"
title: "Swipe-revealed row actions"
kind: "pattern"
summary: "Slide a row to uncover its available actions."
tags: ["animation", "microinteraction", "touch", "lists"]
aliases: ["swipe to delete", "swipe to archive"]
status: "mapped"
source_ids: ["S003", "S084", "S085", "S093"]
updated: "2026-12-20"
---

# Swipe-revealed row actions

## What it does

Reveal actions behind the row as it moves rather than abruptly overlaying buttons.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S003](../sources/S003.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The iOS and general overviews repeat swipe-revealed actions. The inbox study uses archive with a visible undo route. Keep the swipe threshold distinct from a destructive commit and offer ordinary action buttons.

Evidence: [S084](../sources/S084.md), [S085](../sources/S085.md), [S093](../sources/S093.md). These observations do not verify code, timing or production behavior.
