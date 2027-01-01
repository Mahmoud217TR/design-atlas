---
id: "elastic-pull"
title: "Elastic pull"
kind: "pattern"
summary: "A dragged element stretches with resistance and springs back on release."
tags: ["animation", "microinteraction", "gestures", "physics"]
aliases: ["elastic pull", "rubber band drag", "stretchy drag"]
status: "mapped"
source_ids: ["S172"]
updated: "2027-01-01"
---

# Elastic pull

## What it does

Frame-mapped name: pull stretches the element like elastic before it snaps back. Related to elastic boundary feedback, but here the element itself deforms rather than signalling a scroll limit.

## Apply it

Benefit: playful tactility for cards, sheets and pull-to-refresh style gestures. Map drag distance through a resistance curve (diminishing returns), scale/skew subtly along the pull axis, spring back with slight overshoot on release; past a threshold, trigger the action instead of snapping back.

## Constraints

Reduced motion: direct follow without stretch, instant settle. Keyboard alternative for any action the pull triggers. RTL: pull axis geometry is physical, but threshold actions tied to inline direction (swipe-to-archive) must mirror. Cap deformation so text stays readable.

## Related

[Elastic boundary feedback](rubber-band-boundary.md), [Velocity-based drag tilt](velocity-tilt.md).

## Evidence

[S172](../sources/S172.md). Caption/frame-mapped name and behaviour; no implementation tested.
