---
id: "spring-accordion"
title: "Spring accordion"
kind: "pattern"
summary: "Accordion panels open with spring physics \u2014 slight overshoot and settle instead of linear easing."
tags: ["animation", "disclosure", "physics"]
aliases: ["spring accordion", "bouncy accordion"]
status: "mapped"
source_ids: ["S173"]
updated: "2027-01-01"
---

# Spring accordion

## What it does

Caption-named GetLayers section effect: a spring accordion. Distinct from generic accordion disclosure by its motion character.

## Apply it

Benefit: tactile, alive disclosure for FAQs/feature lists when the brand is playful. Animate height with a spring curve (stiffness/damping tuned to settle fast, overshoot small) and fade content in late; measure content height, animate transform scaleY only if text distortion is acceptable — usually animate grid-template-rows/height with FLIP care.

## Constraints

Reduced motion: instant or short fade. Full accordion semantics regardless of motion: button, aria-expanded, region, keyboard order; focus never inside a collapsing panel. Overshoot must not shift surrounding layout repeatedly (CLS) — reserve or overlay. RTL: chevron/indicator placement logical; height motion direction-neutral.

## Related

[Accordion disclosure groups](accordion-navigation.md), [GetLayers](getlayers.md).

## Evidence

[S173](../sources/S173.md). Caption/frame-mapped name and behaviour; no implementation tested.
