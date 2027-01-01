---
id: "block-wipe-transition"
title: "Block wipe page transition"
kind: "pattern"
summary: "A grid of blocks wipes across to cover and reveal the next page."
tags: ["animation", "page-transition", "navigation"]
aliases: ["block wipe", "tile wipe"]
status: "mapped"
source_ids: ["S178"]
updated: "2027-01-01"
---

# Block wipe page transition

## Benefit and use

A graphic, poster-like transition that suits bold brand sites; the block grid can echo a logo grid or pixel motif. Too loud for app navigation.

## Apply it

Overlay a grid of cells, stagger their scale/opacity in a diagonal wave to cover, swap route, reverse to reveal. Keep total under ~600ms and make it interruptible.

## Constraints

Reduced motion: instant swap or plain crossfade. In RTL run the wave from the right. The overlay must not block clicks after reveal or hide focus outlines during transition.

## Evidence

[S178](../sources/S178.md) frame-mapped name only.
