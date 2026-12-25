---
id: "shadergradient"
title: "ShaderGradient"
kind: "reference"
summary: "Editor-designed animated 3D gradients exported as React or Vue component props."
tags: ["resources", "animation", "3d", "hero", "vue"]
aliases: ["shadergradient.co", "ruucm/shadergradient"]
status: "researched"
source_ids: ["S143"]
updated: "2026-12-25"
---

# ShaderGradient

## Purpose and verified scope

Shown in [S143](../sources/S143.md). Repository checked 2026-12-25: MIT code, web editor exporting props/URL config; React Three Fiber package and a Vue 3/Nuxt package via TresJS with SSR fallback and reduced-motion respect per its guide. Figma plugin has a small Pro tier, not needed for code use. Heavy peers: three.js underneath.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** A lit, camera-orbited 3D gradient richer than CSS or preset backgrounds, without writing GLSL, and — omitted by the reel — usable in Vue, with editor URL-as-config that agents handle well.
- **Benefit:** A deliberate dark-and-gold signature hero when three.js cost is already justified.
- **Costs/risks:** Three.js weight for decoration; animated gradients are themselves an AI-era tell, so colors must be brand-derived, slow and subtle, with headline contrast checked across animation phases, including Arabic. Pin versions against peer matching.
- **Verdict:** know it exists — reach scoped to a signature hero; default to CSS/static otherwise.
- **Evidence:** https://github.com/ruucm/shadergradient · https://www.shadergradient.co/

## Evidence

[S143](../sources/S143.md). No installation or runtime test was performed.
