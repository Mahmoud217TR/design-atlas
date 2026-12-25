---
id: "atropos-js"
title: "Atropos JS"
kind: "reference"
summary: "Lightweight 3D parallax tilt library with layered depth, vanilla/React/Web Component builds."
tags: ["resources", "animation", "components", "pointer", "vue"]
aliases: ["atroposjs.com", "nolimits4web/atropos"]
status: "researched"
source_ids: ["S143"]
updated: "2026-12-25"
---

# Atropos JS

## Purpose and verified scope

Shown in [S143](../sources/S143.md) as an animation-library example. Primary site checked 2026-12-25: MIT, about 2KB min+gzip, zero dependencies, pointer and touch support, Web Component build usable in Vue/Svelte/Angular. Mature and stable rather than fast-moving.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** The finished tilt-card effect without pulling a general animation timeline or hand-rolling pointer math and touch handling; against React tilt components in [React Bits](react-bits.md) it wins on Vue and size.
- **Benefit:** Portfolio and QIT product cards and showcase covers, in Vue or Blade.
- **Costs/risks:** Decorative only; reduced-motion and coarse-pointer gating are yours (no reduced-motion claim found). Tilt on text-heavy or Arabic cards hurts readability — keep layers visual and test under dir=rtl.
- **Verdict:** reach for it — scoped to signature tilt/parallax cards; not a general animation system.
- **Evidence:** https://atroposjs.com/ · https://github.com/nolimits4web/atropos

## Evidence

[S143](../sources/S143.md). No installation or runtime test was performed.
