---
id: "gallery-stretch-accordion"
title: "Gallery stretch accordion"
kind: "pattern"
summary: "The hovered or focused gallery photo widens while siblings compress to make room."
tags: ["animation", "layout", "gallery", "hover"]
aliases: ["gallery stretch", "expanding gallery", "image accordion"]
status: "mapped"
source_ids: ["S168"]
updated: "2027-01-01"
---

# Gallery stretch accordion

## What it does

Caption-named: the photo you point at widens and the rest make room — a flex-grow accordion strip.

## Apply it

Benefit: many images previewed in one band with one hero at a time; good for project/room galleries. Animate flex-grow (or grid-template-columns) with object-fit cover; add captions that fade in only on the expanded panel. Provide click/tap and keyboard focus expansion, not hover-only, and a stacked fallback on narrow screens.

## Constraints

RTL: strip order follows inline direction; expansion still works if flex direction is logical — test first/last panel clipping. Reduced motion: instant resize or a simple grid. Compressed panels must keep alt text and remain reachable; do not hide content that exists only in the expanded state from touch users.

## Related

[Accordion disclosure groups](accordion-navigation.md), [Orbit gallery](orbit-gallery.md).

## Evidence

[S168](../sources/S168.md). Caption/frame-mapped name and behaviour; no implementation tested.
