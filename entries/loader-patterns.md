---
id: "loader-patterns"
title: "Loader patterns"
kind: "checklist"
summary: "16 named loading states; choose by wait length and context, not novelty."
tags: ["animation", "loading", "microinteraction"]
aliases: ["loaders", "waiting states"]
status: "partial"
source_ids: ["S189", "S205"]
updated: "2027-01-01"
---

# Loader patterns

## The 16 (S189)

Frame-mapped in order from @uiximran ([S189](../sources/S189.md)); cropped labels flagged: Comet Ring, Elastic Dots, Liquid Fill, Odometer, "…leton Sweep" (unverified completion), Halftone Blob, Tilted Orbit, Pulse Bars, Check Morph, Button Morph, Hourglass Flip, "Infinity Trac…" (unverified), Card Shuffle, Grid Ripple, Thinking Text, Newton's Cradle.

## Benefit and use

Names for briefs, judged against wait context: under ~400ms show nothing or a late spinner (see [Motion polish checklist](motion-polish-checklist.md), [Doherty threshold](doherty-threshold.md)); known-structure waits get [Geometry-matched skeleton](geometry-matched-skeleton.md)/[Skeleton handoff](skeleton-handoff.md); button-local waits get [Button to progress](button-to-progress.md)/[Button progress morph](button-progress-morph.md); completion gets [Checkmark confirmation](checkmark-confirmation.md)/[Progress ring to checkbox](progress-ring-to-checkbox.md). Decorative loaders (Newton's Cradle, Halftone Blob) suit brand moments, not data screens.

## Constraints

Every loader needs a text status for assistive technology and a reduced-motion static equivalent. "Thinking Text" must not fake reasoning content. Arabic status text stays whole-phrase, never letter-animated.

## AI thinking loaders (S205)

Specimen board from @builtbyzeroth ([S205](../sources/S205.md)), ~25 cells inferred from numbering (title numeral cropped, unverified); 12 names legible: Token Stream, Matrix Scan, Orbital Pair, Phase Dial, Pendulum, Cube Wire, Cipher Lock, Shimmer Bar, Liquid Merge, Prism Split, Morph Poly, Elastic Dots. Outer columns and 3 names cropped/unverified, not completed as fact. Full set comment-gated ("loader"), not requested. Decorative AI loaders must pair with truthful status text — see [AI work status](ai-work-status.md).
