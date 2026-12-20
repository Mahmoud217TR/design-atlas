---
id: "battery-charge-feedback"
title: "Battery charge feedback"
kind: "pattern"
summary: "Display a charge level together with charging state."
tags: ["status", "feedback", "animation"]
aliases: []
status: "mapped"
source_ids: ["S085"]
updated: "2026-12-20"
---

# Battery charge feedback

## Source observation

A battery-charge thumbnail combines a numeric level with a charging symbol.

## Adaptation and constraints

Use actual available state, distinguish unknown readings from zero and keep the final level readable without motion. Do not fabricate charging progress.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S085](../sources/S085.md). Read the source records for inspection scope and unfinished extraction.
