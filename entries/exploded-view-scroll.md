---
id: "exploded-view-scroll"
title: "Exploded view on scroll"
kind: "pattern"
summary: "Separate a product or diagram into layers as the user scrolls."
tags: ["animation", "scroll", "product-presentation"]
aliases: ["exploded view"]
status: "mapped"
source_ids: ["S176"]
updated: "2027-01-01"
---

# Exploded view on scroll

## Benefit and use

Turns one product image into an explanation: layers separating on scroll show construction without a diagram page. Worth it for hardware, packaging or architecture heroes; noise for ordinary SaaS sections.

## Apply it

Pin the stage, scrub layer transforms (translate/scale/opacity) from scroll progress, label layers as they separate. Framework-agnostic: CSS scroll-driven animations or GSAP ScrollTrigger; Vue/React only own the stage markup.

## Constraints

Provide a static labelled diagram for reduced motion and no-JS. Keep text out of the moving layers for screen readers; Arabic labels must not be letter-split or mirrored with the artwork. Heavy images need the performance budget from [Performance-fix prompt](performance-fix-prompt.md).

## Evidence

[S176](../sources/S176.md) frame-mapped name; behaviour described from the named effect, not a tested implementation.
