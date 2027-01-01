---
id: "torn-paper-transition"
title: "Torn-paper transition"
kind: "pattern"
summary: "Sections meet at a torn-paper edge that separates to reveal the next."
tags: ["animation", "transition", "visual-style"]
aliases: ["torn paper", "paper tear reveal"]
status: "mapped"
source_ids: ["S173", "S178"]
updated: "2027-01-01"
---

# Torn-paper transition

## What it does

Caption-named GetLayers section effect: a torn-paper transition between sections.

## Apply it

Benefit: tactile, print-like section break for editorial/brand pages. Two jagged clip-path edges (SVG path) part or slide; paper texture and slight shadow sell it. Static torn edge (no motion) already carries most of the effect and is the safe default.

## Constraints

Reduced motion: static torn divider. Ensure text never sits on the jagged edge; contrast at the boundary checked. Horizontal tear is direction-neutral; a side tear mirrors in RTL. Clip-path animation cost: transform the layers, don't animate path points per frame on low-end devices.

## Related

[Film grain overlay](film-grain-overlay.md), [GetLayers](getlayers.md).

## Evidence

[S173](../sources/S173.md). Caption/frame-mapped name and behaviour; no implementation tested.

## S178 provenance

Named "Torn Paper" in [S178](../sources/S178.md); duplicate, provenance only.
