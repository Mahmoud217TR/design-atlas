---
id: "layout-transition"
title: "Layout transition"
kind: "principle"
summary: "Animate meaningful position changes when a layout updates."
tags: ["animation", "interaction-design"]
aliases: []
status: "mapped"
source_ids: ["S111", "S130"]
updated: "2026-12-24"
---

# Layout transition

## Source scope

The caption contrasts movement into place with abrupt jumps.

## Apply or research next

Keep DOM reading order correct, handle resize and interruption, and avoid leaving focus visually detached from its target. This general principle complements specific reorder and delete-collapse patterns.

Advice is a proposed handoff, not recovered source code. No implementation was tested.

## Evidence

[S111](../sources/S111.md). Read the source record for inspection limits.

## December 24 source variation

Grail is described as bringing rows diagonally into view and scaling them into place as an introductory movement. Pointer-responsive images are a distinct variation; no exact entrance curve or mechanism is asserted.

Evidence: [S130](../sources/S130.md). No new runtime verification is claimed.
