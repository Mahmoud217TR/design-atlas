---
id: "geometry-matched-skeleton"
title: "Geometry-matched skeleton"
kind: "pattern"
summary: "Reserve the shape of incoming results while loading."
tags: ["search", "ux", "loading", "layout"]
aliases: []
status: "mapped"
source_ids: ["S027", "S119", "S168"]
updated: "2027-01-01"
---

# Geometry-matched skeleton

## What it does

Match the loading placeholders to the actual result geometry; shimmer is optional and is separate from the space reservation.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Evidence and next research

[S027](../sources/S027.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Reserve image space](image-space-reservation.md), [Skeleton-to-content handoff](skeleton-handoff.md).

## December 22 intake

The new source pairs a skeleton with reserved aspect ratio so loaded media does not move nearby content. This reinforces geometry reservation rather than requiring shimmer or a particular animation.

Evidence: [S119](../sources/S119.md).

## Grey shapes (S168)

@buildwithkiran.ai names skeleton placeholders "grey shapes" that hold space until load ([S168](../sources/S168.md)). Provenance; geometry-matching remains the quality bar — grey boxes that don't match final layout cause the jump they exist to prevent.
