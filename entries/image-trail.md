---
id: "image-trail"
title: "Cursor image trail"
kind: "pattern"
summary: "Images spawn along the pointer path and fade, leaving a trail."
tags: ["animation", "pointer", "gallery", "hover"]
aliases: ["image trail", "cursor trail", "mouse trail"]
status: "mapped"
source_ids: ["S169"]
updated: "2027-01-01"
---

# Cursor image trail

## What it does

Caption-named: pictures follow the mouse, then fade.

## Apply it

Benefit: playful portfolio/agency signature over a hero or list. Spawn thumbnails at distance thresholds along pointer movement, each scaling/rotating slightly and fading out; cap concurrent nodes and reuse a pool. Pointer-fine devices only; content must exist without the trail.

## Constraints

Decorative: aria-hidden, pointer-events none, no essential information in trail images. Reduced motion / touch: disable entirely. Performance: transform/opacity only, decode small thumbs, pause when tab hidden. Direction-neutral for RTL.

## Related

[Cursor label](cursor-label.md), [Cursor spotlight reveal](cursor-spotlight-reveal.md).

## Evidence

[S169](../sources/S169.md). Caption/frame-mapped name and behaviour; no implementation tested.
