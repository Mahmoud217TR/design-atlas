---
id: "active-indicator-glide"
title: "Gliding active indicator"
kind: "pattern"
summary: "Move the selection pill between navigation items."
tags: ["animation", "microinteraction", "navigation", "tabs", "sidebar"]
aliases: []
status: "mapped"
source_ids: ["S001", "S002"]
updated: "2026-12-20"
---

# Gliding active indicator

## What it does

Lead with the forward edge and let the trailing edge settle. Apply the same mechanism to tabs or a sidebar.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S001](../sources/S001.md), [S002](../sources/S002.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.
