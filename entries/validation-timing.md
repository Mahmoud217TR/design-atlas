---
id: "validation-timing"
title: "Validation timing"
kind: "pattern"
summary: "Show errors at useful moments and re-check corrections."
tags: ["frontend", "quality", "forms"]
aliases: []
status: "mapped"
source_ids: ["S022", "S032", "S119"]
updated: "2026-12-22"
---

# Validation timing

## What it does

Prefer validation after blur or submit for many fields, then update an already-shown error as it is corrected. Another source demonstrates early password feedback; choose timing per field.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Evidence and next research

[S022](../sources/S022.md), [S032](../sources/S032.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Early password progress feedback](password-progress.md), [Recoverable request errors](recoverable-errors.md).

## December 22 intake

The seven-detail caption repeats validation on blur rather than interrupting every keystroke. This adds provenance; the existing per-field exception for live password guidance and rechecking an already-shown error still applies. These are UX choices, not a reliable test of whether AI wrote a website.

Evidence: [S119](../sources/S119.md).
