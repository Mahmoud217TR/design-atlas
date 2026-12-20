---
id: "expanding-rail"
title: "Expandable labeled rail"
kind: "pattern"
summary: "Switch between an icon dock and labeled navigation."
tags: ["navigation", "sidebar", "animation", "dashboard"]
aliases: []
status: "mapped"
source_ids: ["S008", "S002", "S100"]
updated: "2026-12-20"
---

# Expandable labeled rail

## What it does

Expand the rail when labels are needed. The Fintrack example adds a glass-like treatment and a keyboard toggle; it does not require that visual style.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Constraints

Expose the toggle as a real control. A shortcut such as Command-B may conflict with browser or editor behavior; scope and document any shortcut.

## Evidence and next research

[S008](../sources/S008.md), [S002](../sources/S002.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Gliding active indicator](active-indicator-glide.md), [Origin-aware popover](origin-aware-popover.md).


Additional overlapping source evidence: [S100](../sources/S100.md). No distinct behavior was established beyond the existing scope.
