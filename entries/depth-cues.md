---
id: "depth-cues"
title: "Depth and volume cues"
kind: "principle"
summary: "Use depth to clarify spatial relationships."
tags: ["ux", "interaction-design", "animation"]
aliases: []
status: "mapped"
source_ids: ["S009", "S085", "S094", "S103", "S104"]
updated: "2026-12-20"
---

# Depth and volume cues

## What it does

Shadows, perspective and layering should explain structure rather than merely increase visual noise.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S009](../sources/S009.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The general overview includes a tilted-card example; the motion overview uses a volume-oriented label. Both are further examples of depth presentation, without establishing pointer tracking, drag velocity or a particular 3D renderer.

Evidence: [S085](../sources/S085.md), [S094](../sources/S094.md). These observations do not verify code, timing or production behavior.


## Further source context

The typography list includes solid and outlined extrusion variants. Treat these as ways of presenting letter volume; a named depth style does not establish camera motion or a 3D rendering library.

Evidence: [S103](../sources/S103.md). This does not verify a working implementation.


## Further source context

The card poster contrasts offset backing, stacked layers, raised shadows and inset shading. Use their depth relationship consistently; a stronger shadow is not automatically a more important or clickable card.

Evidence: [S104](../sources/S104.md). This does not verify a working implementation.
