---
id: "touch-target-sizing"
title: "Comfortable hit areas"
kind: "principle"
summary: "Make controls easier to activate without enlarging icons."
tags: ["layout", "spacing", "accessibility", "touch"]
aliases: []
status: "mapped"
source_ids: ["S004", "S009", "S022", "S046", "S119"]
updated: "2026-12-22"
---

# Comfortable hit areas

## What it does

One caption suggests 48-pixel buttons with 8-pixel gaps; another suggests a 44-pixel icon hit area. These are design examples, not a universal standards statement.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Constraints

Keep expanded hit regions from overlapping adjacent controls. Verify the actual target-size requirement for the project rather than calling every 44/48px recommendation WCAG.

## Labeled-row variant

The new example makes the labeled row the target, with a 48px minimum height in that design. A small visual switch need not be the entire activation area; avoid competing nested controls.

## Evidence and next research

[S004](../sources/S004.md), [S009](../sources/S009.md), [S022](../sources/S022.md), [S046](../sources/S046.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Target size and distance](fitts-targets.md).

## December 22 intake

The caption repeats a 44×44px hit area even for small icons. Keep that attributed design recommendation separate from any standards claim and retain nonoverlapping target regions. No new mechanism was added.

Evidence: [S119](../sources/S119.md).
