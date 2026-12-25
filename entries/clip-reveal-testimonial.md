---
id: "clip-reveal-testimonial"
title: "Clip-reveal testimonial scroll"
kind: "pattern"
summary: "Testimonials scale in with a clipping reveal on scroll, with slight image parallax."
tags: ["animation", "layout", "content", "conversion"]
aliases: ["clip reveal testimonial"]
status: "mapped"
source_ids: ["S162"]
updated: "2026-12-25"
---

# Clip-reveal testimonial scroll

## What it does

Caption: each testimonial scales in with a clipping effect as you scroll, images carrying a little parallax.

## Benefit and use when

Use when social proof is a headline section (agency/studio) and each quote deserves its own beat; the clip gives editorial polish without a carousel's hidden-content problem.

## Constraints

Quotes must be readable without scroll-jacking; content exists in DOM order for screen readers. Reduced motion: plain stacked quotes. RTL: clip origin and parallax direction mirror with reading direction; Arabic quote text itself never letter-animated.

## Related

[Masked-panel testimonial](masked-panel-testimonial.md), [Scroll-built card stack](scroll-card-stack.md).

## Evidence

[S162](../sources/S162.md), caption-level only: pattern described by the creator; live example links were comment-gated and not requested, visuals not frame-inspected in this intake. Compare [Triloe testimonial composition](triloe-testimonial-composition.md) for a static composition reference. No installation or runtime test was performed.
