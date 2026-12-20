---
id: "drag-lift-reorder"
title: "Lifted drag and reorder"
kind: "pattern"
summary: "Lift a dragged card while siblings make space."
tags: ["animation", "microinteraction", "drag", "lists"]
aliases: []
status: "mapped"
source_ids: ["S003", "S085"]
updated: "2026-12-20"
---

# Lifted drag and reorder

## What it does

Coordinate elevation, shadow and sibling displacement so the prospective insertion position is apparent.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S003](../sources/S003.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


Additional overlapping source evidence: [S085](../sources/S085.md). No distinct behavior was established beyond the existing scope.
