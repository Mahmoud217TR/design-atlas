---
id: "folding-menu-rows"
title: "Folding menu rows"
kind: "pattern"
summary: "Unfold successive menu rows while making room in the surrounding layout."
tags: ["animation", "menus", "navigation", "layout"]
aliases: []
status: "mapped"
source_ids: ["S096", "S130"]
updated: "2026-12-24"
---

# Folding menu rows

## Source observation

The poster describes rows opening downward like folded paper and displacing later rows.

## Adaptation and constraints

Match actual layout space to the visual movement, keep reading order stable and support interrupted closing. A transform alone must not leave the next row covered.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S096](../sources/S096.md). Read the source records for inspection scope and unfinished extraction.

## December 24 source variation

Graphic Hunters is described as rows unfolding during scrolling to introduce services. The same expanding/folding row idea can be adapted outside menus; keep content in normal document order and do not infer a folding renderer or exact transform.

Evidence: [S130](../sources/S130.md). No new runtime verification is claimed.
