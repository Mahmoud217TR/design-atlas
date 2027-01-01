---
id: "shrinking-headline-header"
title: "Shrinking headline into header"
kind: "pattern"
summary: "A large hero headline slides up and settles into the sticky menu as the page scrolls."
tags: ["animation", "scroll", "typography", "navigation", "sticky"]
aliases: ["shrinking headline", "headline to nav", "sticky headline shrink"]
status: "mapped"
source_ids: ["S168"]
updated: "2027-01-01"
---

# Shrinking headline into header

## What it does

Caption-named: the headline slides up into the menu on scroll, shrinking from display size to nav size.

## Apply it

Benefit: brand presence without a second logo lockup; the hero and header read as one object. Drive scale/translate from scroll progress (CSS scroll-driven animation or a rAF lerp), interpolating font-size via transform scale to avoid reflow, and swap to the real nav link at the end state for semantics. Reserve header height so content does not jump.

## Constraints

Arabic display type: scale the whole word, never per-letter; check descenders/diacritics at small size and line-height clipping during scale. Reduced motion: headline simply scrolls away and a static header appears. The shrunken headline must remain a real link with a visible focus ring.

## Related

[Sticky-header anchor offset](sticky-anchor-offset.md), [Pinned story heading](pinned-story-heading.md).

## Evidence

[S168](../sources/S168.md). Caption/frame-mapped name and behaviour; no implementation tested.
