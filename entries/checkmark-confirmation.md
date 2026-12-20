---
id: "checkmark-confirmation"
title: "Drawn success confirmation"
kind: "pattern"
summary: "Draw a completion mark after an action succeeds."
tags: ["animation", "microinteraction", "confirmation", "settings"]
aliases: []
status: "mapped"
source_ids: ["S003", "S014", "S036"]
updated: "2026-12-20"
---

# Drawn success confirmation

## What it does

Sequence a ring and tick drawing. A later source adds a short confirmation pulse as a variant of the same success feedback.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Constraints

Animate only after confirmed success. A success mark must not silently stand in for an unsaved setting.

## Evidence and next research

[S003](../sources/S003.md), [S014](../sources/S014.md), [S036](../sources/S036.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.
