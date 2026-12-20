---
id: "origin-aware-popover"
title: "Origin-aware popover"
kind: "pattern"
summary: "Open a panel from its triggering control."
tags: ["animation", "microinteraction", "navigation", "popover"]
aliases: []
status: "mapped"
source_ids: ["S001", "S002", "S094", "S096"]
updated: "2026-12-20"
---

# Origin-aware popover

## What it does

Set the opening origin relative to the trigger so the spatial connection survives repositioning.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S001](../sources/S001.md), [S002](../sources/S002.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The motion overview reinforces trigger-aware origins. The menu poster describes dots from a kebab trigger becoming action icons in its popover. Preserve a clear relationship to the trigger and manage focus independently of the visual transformation.

Evidence: [S094](../sources/S094.md), [S096](../sources/S096.md). These observations do not verify code, timing or production behavior.
