---
id: "film-grain-overlay"
title: "Film grain overlay"
kind: "pattern"
summary: "Animated noise grain over flat colour for a printed, photographic texture."
tags: ["visual-style", "texture", "backgrounds"]
aliases: ["film grain", "noise overlay", "grain texture"]
status: "mapped"
source_ids: ["S169"]
updated: "2027-01-01"
---

# Film grain overlay

## What it does

Caption-named: flat colour starts to look printed.

## Apply it

Benefit: kills banding on dark gradients and adds analogue warmth to dark+gold surfaces cheaply. A tiled noise PNG/SVG feTurbulence at low opacity, optionally stepped-animated (few frames, jump cuts) above backgrounds but below text, pointer-events none.

## Constraints

Keep opacity low enough that text contrast ratios survive — measure with grain applied. Animated grain is motion: freeze it under reduced motion. Performance: small tile, transform steps only; full-screen SVG turbulence filters can be GPU-expensive on Android. Direction-neutral.

## Related

[Dark-mode surface elevation](dark-surface-elevation.md), [Liquid section transition](liquid-section-transition.md).

## Evidence

[S169](../sources/S169.md). Caption/frame-mapped name and behaviour; no implementation tested.
