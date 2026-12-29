---
id: "icon-swap-toggle"
title: "Icon swap toggle"
kind: "pattern"
summary: "A control icon morphs/swaps into its opposite-state icon, e.g. hamburger to close."
tags: ["animation", "microinteraction", "navigation", "menus"]
aliases: ["icon swap"]
status: "mapped"
source_ids: ["S165"]
updated: "2026-12-29"
---

# Icon swap toggle

## What it does

Frame-observed: the hamburger icon swaps toward a close/X as the menu opens — one control, two states, the icon itself carries the state change.

## Benefit and use when

Use wherever one button toggles a surface (menu, search, play/pause, expand/collapse): a morphing icon teaches that the same control reverses the action, better than two unrelated icons cutting. The hamburger-to-X line morph is the canonical case.

## Implementation sketch

SVG lines with animated transforms (outer lines rotate/translate into an X, middle line fades/scales), or two stacked icons crossfading with rotation/scale. Framework-agnostic CSS transitions on a state class; Vue/React bind `aria-expanded` to the same state.

## Constraints

RTL: hamburger/X are symmetric, but directional icons (arrows, chevrons) must mirror. Reduced motion: instant swap. The accessible name must change with state ("Open menu"/"Close menu") — the icon morph alone conveys nothing to screen readers. Keep hit area constant through the morph.

## Evidence

[S165](../sources/S165.md), frame-mapped from sampled frames (muted, audio not transcribed). No runtime implementation was tested.
