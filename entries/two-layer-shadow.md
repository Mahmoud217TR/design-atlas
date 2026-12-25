---
id: "two-layer-shadow"
title: "Two-layer contact and ambient shadow"
kind: "pattern"
summary: "Ground a card with a tight contact shadow plus a wide soft ambient layer in low-opacity black, not one even halo."
tags: ["ux", "composition", "dark-ui", "quality"]
aliases: ["dirty shadows", "contact shadow"]
status: "mapped"
source_ids: ["S145"]
updated: "2026-12-25"
---

# Two-layer contact and ambient shadow

## What it does

[S145](../sources/S145.md) contrasts one big even dark halo, which reads dirty, with two layers: a tight contact shadow directly under the card (frame-reconstructed around `0 2px 5px` at low opacity) and a wide soft ambient layer pushed down with negative spread (around `0 45px 90px -30px`). Color rule from the reel: black at low opacity, never grey, because grey goes dirty on color. Exact CSS was not shown verbatim; values are reconstruction.

## Apply it

Use one shadow recipe per depth level (page, card, menu, dialog) rather than inventing per component, paired with hairline borders and radius that grows with surface size. On dark surfaces, elevation mostly comes from surface lightness — see [Dark-mode surface elevation](dark-surface-elevation.md) — with shadows kept subtle and downward. Direction-neutral, so RTL layouts need no mirroring.

## Constraints

A stronger shadow is not automatically a more important or clickable card; keep the ladder consistent with actual stacking. Check contrast of text over shadowed edges and performance of large blur radii on low-end Android.

## Related

[Depth and volume cues](depth-cues.md), [Wensity UI](wensity-ui.md).

## Evidence

[S145](../sources/S145.md). No installation or runtime test was performed.
