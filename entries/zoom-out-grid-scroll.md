---
id: "zoom-out-grid-scroll"
title: "Zoom-out grid on scroll"
kind: "pattern"
summary: "A full-bleed image zooms out into a grid cell as scrolling continues."
tags: ["animation", "scroll", "layout"]
aliases: ["zoom out grid"]
status: "mapped"
source_ids: ["S176"]
updated: "2027-01-01"
---

# Zoom-out grid on scroll

## Benefit and use

Gives a gallery a cinematic entry: one hero image resolving into the grid tells the user the grid is the destination. Use once per page at most.

## Apply it

Scrub scale/position from full-bleed to the target cell rect (FLIP-style), then hand off to the real grid. Keep the final cell identical to the grid item to avoid a jump.

## Constraints

Reduced motion: show the grid directly. In RTL the target cell is the first cell on the right; compute from rects, do not hard-code left. Reserve aspect-ratio space so layout does not shift.

## Evidence

[S176](../sources/S176.md) frame-mapped name only.
