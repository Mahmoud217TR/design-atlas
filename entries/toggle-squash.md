---
id: "toggle-squash"
title: "Squashing toggle"
kind: "pattern"
summary: "Stretch a moving switch thumb, then restore its shape."
tags: ["animation", "microinteraction"]
aliases: []
status: "mapped"
source_ids: ["S001"]
updated: "2026-12-20"
---

# Squashing toggle

## What it does

Animate thumb position and scale together; return to its resting circle after travel.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S001](../sources/S001.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Squash and stretch](squash-stretch.md), [Unambiguous toggle state](clear-toggle-state.md).
