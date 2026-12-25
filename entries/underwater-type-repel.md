---
id: "underwater-type-repel"
title: "Underwater type-repel hero"
kind: "pattern"
summary: "Oversized type warps and repels around a product image with watery distortion."
tags: ["animation", "hero", "typography", "3d"]
aliases: ["Underwater Page Repel", "OSTRANDER"]
status: "mapped"
source_ids: ["S158"]
updated: "2026-12-25"
---

# Underwater type-repel hero

## What it does

Frame-observed: oversized type distorts/repels around a central product image with an underwater refraction feel (example OSTRANDER / Miles Okoro; last word of the on-screen title was partially cut).

## Benefit and use when

Use for a single hero product where tactility matters (drink, skincare, audio): the type reacting to the product sells materiality without extra copy.

## Constraints

Distortion must never make the headline unreadable at rest; keep a clean static fallback and reduced-motion state. Arabic type: shader displacement can break joining/legibility — test with real Arabic strings or restrict the effect to Latin display words. WebGL cost and pointer-only interaction need touch/static equivalents.

## Related

[Giant-type hero](giant-type-hero.md), [Layered photographic wordmark](layered-photo-wordmark.md).

## Evidence

[S158](../sources/S158.md), frame-mapped from sampled frames (muted, audio not transcribed); exact titles for items 4–5 were unverified and are recorded as unknowns, not entries. No installation or runtime test was performed.
