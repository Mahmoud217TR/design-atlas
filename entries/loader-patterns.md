---
id: "loader-patterns"
title: "Loader patterns"
kind: "checklist"
summary: "16 named loading states; choose by wait length and context, not novelty."
tags: ["animation", "loading", "microinteraction"]
aliases: ["loaders", "waiting states"]
status: "partial"
source_ids: ["S189"]
updated: "2027-01-01"
---

# Loader patterns

## The 16 (S189)

Frame-mapped in order from @uiximran ([S189](../sources/S189.md)); cropped labels flagged: Comet Ring, Elastic Dots, Liquid Fill, Odometer, "…leton Sweep" (unverified completion), Halftone Blob, Tilted Orbit, Pulse Bars, Check Morph, Button Morph, Hourglass Flip, "Infinity Trac…" (unverified), Card Shuffle, Grid Ripple, Thinking Text, Newton's Cradle.

## Benefit and use

Names for briefs, judged against wait context: under ~400ms show nothing or a late spinner (see [Motion polish checklist](motion-polish-checklist.md), [Doherty threshold](doherty-threshold.md)); known-structure waits get [Geometry-matched skeleton](geometry-matched-skeleton.md)/[Skeleton handoff](skeleton-handoff.md); button-local waits get [Button to progress](button-to-progress.md)/[Button progress morph](button-progress-morph.md); completion gets [Checkmark confirmation](checkmark-confirmation.md)/[Progress ring to checkbox](progress-ring-to-checkbox.md). Decorative loaders (Newton's Cradle, Halftone Blob) suit brand moments, not data screens.

## Constraints

Every loader needs a text status for assistive technology and a reduced-motion static equivalent. "Thinking Text" must not fake reasoning content. Arabic status text stays whole-phrase, never letter-animated.
