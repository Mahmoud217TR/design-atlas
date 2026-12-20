---
id: "folding-menu-rows"
title: "Folding menu rows"
kind: "pattern"
summary: "Unfold successive menu rows while making room in the surrounding layout."
tags: ["animation", "menus", "navigation", "layout"]
aliases: []
status: "mapped"
source_ids: ["S096"]
updated: "2026-12-20"
---

# Folding menu rows

## Source observation

The poster describes rows opening downward like folded paper and displacing later rows.

## Adaptation and constraints

Match actual layout space to the visual movement, keep reading order stable and support interrupted closing. A transform alone must not leave the next row covered.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S096](../sources/S096.md). Read the source records for inspection scope and unfinished extraction.
