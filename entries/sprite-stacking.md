---
id: "sprite-stacking"
title: "Sprite Stacking (ply2d)"
kind: "reference"
summary: "Fake-3D rotatable pixel objects from stacked PNG layers, with a zero-WebGL canvas renderer."
tags: ["resources", "animation", "ai", "frontend"]
aliases: ["ply2d", "danielwh2/ply2d"]
status: "researched"
source_ids: ["S152"]
updated: "2026-12-25"
---

# Sprite Stacking (ply2d)

## Purpose and verified scope

Named in [S152](../sources/S152.md); renamed to ply2d in December 2026, skill surviving under `skills/sprite-stacking/`. Checked 2026-12-25: MIT, about 3.1k stars — the reel's 2,000-stars-in-a-month claim verified true. An agent draws four orthographic views, a Python slicer carves voxels and cuts a horizontal layer strip; layers rotate and lift per slice on canvas. The ply2d library adds a small zero-dependency TypeScript renderer and model importers. No Vue adapter; wrap the vanilla renderer.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** A cheap delight moment — a rotatable pixel object with no WebGL or GPU cost — and deterministic, ownable assets instead of image generation.
- **Benefit:** Portfolio or landing hero, mini-game, or retro visualisation accent in Vue via a thin wrapper. Canvas is RTL-irrelevant.
- **Costs/risks:** Five-week-old single-author pre-1.0 project — pin version and review skill scripts. Pixel-art scope only; the README itself lists when to use a real 3D engine instead.
- **Verdict:** know it exists — reach scoped to pixel-art fake-3D moments.
- **Evidence:** https://github.com/danielwh2/ply2d

## Evidence

[S152](../sources/S152.md). No installation or runtime test was performed.
