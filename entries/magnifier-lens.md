---
id: "magnifier-lens"
title: "Magnifier lens"
kind: "pattern"
summary: "A lens follows the pointer, magnifying the content beneath it."
tags: ["animation", "pointer", "zoom", "gallery"]
aliases: ["magnifier", "lens zoom", "loupe"]
status: "mapped"
source_ids: ["S173"]
updated: "2027-01-01"
---

# Magnifier lens

## What it does

Caption-named GetLayers section effect: a magnifier lens over content.

## Apply it

Benefit: product detail inspection (fabric, print, map) without leaving the page. Render a scaled clone inside a circular clip following the pointer, offset so the lens centre maps to the point beneath; or scale a background-position. Provide click-to-zoom / pinch and keyboard zoom alternatives — hover lens alone excludes touch and keyboard users.

## Constraints

Reduced motion: lens snaps without trailing lag. Magnified clone is decorative duplication: aria-hidden, real content accessible at normal size, alt text complete. RTL: lens geometry physical, no mirroring; ensure it doesn't cover the text being read on small screens — disable below a breakpoint.

## Related

[Cursor spotlight reveal](cursor-spotlight-reveal.md), [GetLayers](getlayers.md).

## Evidence

[S173](../sources/S173.md). Caption/frame-mapped name and behaviour; no implementation tested.
