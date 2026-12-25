---
id: "shrinking-hero"
title: "Shrinking hero reveal"
kind: "pattern"
summary: "Hero that starts oversized/full-bleed and shrinks into its resting frame as the page settles or scrolls."
tags: ["animation", "hero", "homepage", "scroll"]
aliases: ["shrinking hero", "lassie.ai"]
status: "mapped"
source_ids: ["S157"]
updated: "2026-12-25"
---

# Shrinking hero reveal

## What it does

Caption names a "shrinking hero" at lassie.ai: the inverse of [Expanding hero reveal](expanding-hero-reveal.md) — the hero media begins dominant and contracts into the layout, revealing surrounding chrome/copy.

## Benefit and use when

Use when the product visual should own the first beat but the page still needs a conventional header/copy frame immediately after; the shrink hands attention from spectacle to reading. Works for SaaS/product heroes where a full-screen video would otherwise bury the CTA.

## Constraints

Keep headline/CTA readable and clickable in both states; do not animate layout in a way that shifts text under the reader (CLS). Reduced motion: land directly in the resting frame. RTL: shrink toward the inline-end or center, not a hard-coded left anchor; mirror any directional easing origin.

## Related

[Expanding hero reveal](expanding-hero-reveal.md), [Circular hero reveal](circular-hero-reveal.md).

## Evidence

[S157](../sources/S157.md), caption-level only: pattern name and live domain named by the creator; the live sites were not inspected in this intake, and the MCP guide was comment-gated and not requested. No installation or runtime test was performed.
