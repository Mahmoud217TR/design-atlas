---
id: "velocity-tilt"
title: "Velocity-based drag tilt"
kind: "pattern"
summary: "Tilt a dragged item according to movement speed."
tags: ["animation", "microinteraction"]
aliases: []
status: "mapped"
source_ids: ["S001", "S172"]
updated: "2027-01-01"
---

# Velocity-based drag tilt

## What it does

Derive bounded rotation from drag velocity, then damp it back to neutral when movement stops.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S001](../sources/S001.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Drag tilt (S172)

@aimn.dev's "drag tilt" ([S172](../sources/S172.md)) is this velocity-based tilt named for prompting. Provenance only; see also [Pointer tilt card](tilt-card-pointer.md) for hover lean, a different behaviour.
