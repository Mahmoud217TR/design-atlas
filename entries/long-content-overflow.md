---
id: "long-content-overflow"
title: "Long-content overflow and recovery"
kind: "pattern"
summary: "Keep unpredictable names inside their layout while preserving the full value."
tags: ["content", "layout", "responsive", "accessibility"]
aliases: ["ellipsis", "text truncation", "long names"]
status: "mapped"
source_ids: ["S119"]
updated: "2026-12-22"
---

# Long-content overflow and recovery

## What it does

The owner-selected slide 5 shows a team list with a long name disrupting a row, followed by a cleaner truncated version. The caption recommends ellipsis and access to the full name on hover.

## Apply it

Test actual long names, localization and narrow widths. Allow wrapping when users need the full text for comparison; when truncation is appropriate, retain the original value and provide a discoverable way to inspect it. Support focus/tap or a detail view as needed rather than making hover the only route.

Truncation protects layout but can hide differences between similar records. Keep essential identity or decision-making information available without precision pointer interaction.

## Evidence

[S119](../sources/S119.md): selected-slide still plus caption; live tooltip behavior and carousel animation were not tested.
