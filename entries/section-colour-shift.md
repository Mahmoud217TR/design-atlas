---
id: "section-colour-shift"
title: "Section colour shift on scroll"
kind: "pattern"
summary: "Page background colour transitions as each section enters the viewport."
tags: ["animation", "scroll", "color", "layout"]
aliases: ["colour shift", "color shift", "background shift sections"]
status: "mapped"
source_ids: ["S169", "S176"]
updated: "2027-01-01"
---

# Section colour shift on scroll

## What it does

Caption-named: each section changes the background.

## Apply it

Benefit: chaptering long marketing pages without hard bands; palette itself signals progress. Interpolate a CSS variable for background (and paired foreground tokens) from section intersection/progress; transition colours, not layout. Every state must keep text contrast ≥4.5:1 — design the pairs, don't interpolate blindly through muddy midpoints.

## Constraints

Reduced motion: instant swap at section boundary or static per-section backgrounds. Dark+gold: shift within dark family rather than flipping light/dark repeatedly. Direction-neutral; ensure focus rings stay visible on every background.

## Related

[Base and accent palette](base-and-accent-palette.md), [Text contrast](text-contrast.md).

## Evidence

[S169](../sources/S169.md). Caption/frame-mapped name and behaviour; no implementation tested.

## S176 provenance

Named "Colour Shift" in [S176](../sources/S176.md); duplicate of this entry, provenance only.
