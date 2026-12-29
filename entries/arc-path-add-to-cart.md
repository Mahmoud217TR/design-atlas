---
id: "arc-path-add-to-cart"
title: "Arc-path add-to-cart flight"
kind: "pattern"
summary: "The product thumbnail flies along an arc from the add button to the cart, landing as the badge increments."
tags: ["animation", "microinteraction", "commerce", "feedback"]
aliases: ["arc paths", "fly to cart"]
status: "mapped"
source_ids: ["S165"]
updated: "2026-12-29"
---

# Arc-path add-to-cart flight

## What it does

Frame-observed: tapping Add to cart sends the product thumbnail along a curved arc to the cart icon; the badge then shows "1". The destination, not just the tap, is confirmed.

## Benefit and use when

Use in commerce/list UIs where the cart or collection target is off the tapped card: the flight teaches where the item went and makes the badge increment legible. Worth it for save/favourite/download targets too; skip for high-frequency bulk adds where flights queue up.

## Implementation sketch

FLIP-style: clone the thumbnail into a fixed-position layer, animate transform along a quadratic Bézier (Web Animations API with `offset-path: path(...)` where supported, or manual interpolation in Vue/React), scale down and fade into the target, then increment the badge with a small pulse. Cancel/complete instantly on rapid repeat taps; never block the underlying add action on the animation.

## Constraints

RTL: the arc's horizontal direction and control point mirror with layout — compute from actual source/target rects, never hardcode left-to-right. Reduced motion: badge pulse only, no flight. Announce the add via aria-live; the flying clone is decorative (`aria-hidden`, pointer-events none).

## Evidence

[S165](../sources/S165.md), frame-mapped from sampled frames (muted, audio not transcribed). No runtime implementation was tested.
