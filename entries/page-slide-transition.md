---
id: "page-slide-transition"
title: "Page slide transition"
kind: "pattern"
summary: "The next page slides in from the side over or beside the current one."
tags: ["animation", "transition", "navigation"]
aliases: ["page slide", "slide page transition"]
status: "mapped"
source_ids: ["S168", "S178"]
updated: "2027-01-01"
---

# Page slide transition

## What it does

Caption-named: the next page comes in from the side.

## Apply it

Benefit: spatial model for linear flows (onboarding, checkout steps, galleries). Translate the incoming view from inline-end for forward, inline-start for back, with the outgoing view parallaxing slightly; View Transitions API or a router-level transform both work in Vue. Keep it for genuinely sequential navigation, not every route.

## Constraints

RTL: forward is leftward in Arabic — derive direction from dir, not hardcoded left/right, or the spatial model inverts. Reduced motion: cut or fade. Manage focus to the new heading and prevent horizontal scrollbars during the slide (overflow clip on the wrapper).

## Related

[Curtain page transition](curtain-page-transition.md), [Shared-element transition](shared-element-transition.md).

## Evidence

[S168](../sources/S168.md). Caption/frame-mapped name and behaviour; no implementation tested.

## S178 variants

"Panel Slide" and "Image Slide" in [S178](../sources/S178.md) are slide-family variants; in RTL the incoming panel enters from the left (forward = leftward). Provenance only.
