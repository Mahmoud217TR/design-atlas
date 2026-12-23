---
id: "image-space-reservation"
title: "Reserve image space"
kind: "pattern"
summary: "Keep image loading from shifting surrounding layout."
tags: ["frontend", "quality", "layout", "performance"]
aliases: []
status: "mapped"
source_ids: ["S022", "S119", "S121"]
updated: "2026-12-23"
---

# Reserve image space

## What it does

Provide intrinsic width and height or an appropriate aspect ratio before image bytes arrive.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Evidence and next research

[S022](../sources/S022.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## December 22 intake

The caption repeats reserving a fixed aspect ratio before image load and pairing it with a skeleton. Select dimensions from actual content rather than imposing one ratio everywhere. This is provenance for the existing layout-stability mechanism.

Evidence: [S119](../sources/S119.md).

## December 23 source

Reinforces allocating the final geometry throughout loading, including non-image content. Pair with geometry-matched skeletons where needed.

Evidence: [S121](../sources/S121.md).
