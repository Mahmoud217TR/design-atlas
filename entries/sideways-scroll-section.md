---
id: "sideways-scroll-section"
title: "Sideways scroll section"
kind: "pattern"
summary: "Vertical scrolling drives a horizontal pan across a wide section."
tags: ["animation", "scroll", "layout"]
aliases: ["sideways scroll", "horizontal scroll section", "scrolljack horizontal"]
status: "mapped"
source_ids: ["S169", "S176"]
updated: "2027-01-01"
---

# Sideways scroll section

## What it does

Caption-named: you scroll down and the page moves across — a pinned section translating X with scroll progress.

## Apply it

Benefit: gallery/timeline breadth inside a vertical page. Pin with GSAP ScrollTrigger or CSS scroll-driven animation; map progress to translateX of a track wider than the viewport. Budget the scroll length to the content (roughly 1:1) and show progress; release cleanly at both ends.

## Constraints

RTL: horizontal travel direction and start edge mirror — derive sign from dir and test. Keyboard/touch: pinned scrolljacking can trap; ensure focusable items inside remain reachable and the section is skippable. Reduced motion: fall back to a native horizontal scroller or stacked layout. Mobile: often better as swipe carousel.

## Related

[Scroll-linked horizontal text](scroll-horizontal-text.md), [GSAP](gsap.md), [Diagonal testimonial slider](diagonal-testimonial-slider.md).

## Evidence

[S169](../sources/S169.md). Caption/frame-mapped name and behaviour; no implementation tested.

## S176 variant

Named "Horizontal Slide" in [S176](../sources/S176.md); same behaviour, provenance only.
