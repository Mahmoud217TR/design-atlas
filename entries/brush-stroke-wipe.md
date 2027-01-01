---
id: "brush-stroke-wipe"
title: "Brush-stroke wipe transition"
kind: "pattern"
summary: "A painted brush stroke wipes across to reveal the next section or image."
tags: ["animation", "transition", "reveal"]
aliases: ["brush wipe", "brush stroke reveal", "paint wipe"]
status: "mapped"
source_ids: ["S173"]
updated: "2027-01-01"
---

# Brush-stroke wipe transition

## What it does

Caption-named GetLayers section effect: a brush-stroke wipe — an irregular painted edge masks the incoming content.

## Apply it

Benefit: editorial/handmade reveal that suits brand storytelling better than a straight clip. Animate an SVG mask path or a sprite of brush frames translating across; edge texture does the work, so keep duration moderate and content swap at full cover or progressive reveal.

## Constraints

Reduced motion: fade. Mask must not clip focus outlines or text during rest state. Wipe direction: follow reading direction (inline-start → inline-end), mirrored in RTL. Large masked images can be paint-heavy on Android — test.

## Related

[Liquid section transition](liquid-section-transition.md), [GetLayers](getlayers.md).

## Evidence

[S173](../sources/S173.md). Caption/frame-mapped name and behaviour; no implementation tested.
