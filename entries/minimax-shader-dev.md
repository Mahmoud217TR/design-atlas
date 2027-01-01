---
id: "minimax-shader-dev"
title: "MiniMax shader-dev skill"
kind: "reference"
summary: "Agent skill for bespoke raw-GLSL/WebGL2 shader effects from technique references."
tags: ["resources", "ai", "animation", "3d", "shaders"]
aliases: ["MiniMax-AI/skills", "shader-dev"]
status: "researched"
source_ids: ["S167"]
updated: "2026-12-29"
---

# MiniMax shader-dev skill

## Purpose and verified scope

Slide 6 of [S167](../sources/S167.md). Checked 2026-12-29: `skills/shader-dev/` in MiniMax-AI/skills, MIT, 14,037 stars, beta repo, no API key needed. Raw GLSL/WebGL2, no Three.js, ShaderToy-style with WebGL2 adaptation rules. The slide's "36 procedural effects" is mislabelled: 37 technique files (including audio and debugging), the index lists 36 and omits voxel-rendering, and its structure diagram says 38 — count is internally sloppy, date-stamp any figure. Official install is whole-repo plugin/clone; single-skill `npx skills add … --skill shader-dev` is third-party-index only.

## Benefit analysis

- **What it adds:** Bespoke shader range beyond [ShaderGradient](shadergradient.md)'s preset, and a free/open route where [Scroll Shaders](scroll-shaders.md) is paid. The `procedural-2d-pattern` technique explicitly includes Islamic geometric patterns — a relevant motif source for Arabic-facing work.
- **Benefit:** Vanilla output drops into Vue/Blade for a one-off hero effect without a 3D engine.
- **Costs/risks:** Lifecycle, reduced-motion and poster fallback are on the implementer; beta churn; whole-repo install weight. Directionless effects raise no RTL issue, but overlay text contrast remains a manual check.
- **Verdict:** know it exists — reach scoped to a bespoke shader hero.
- **Evidence:** https://github.com/MiniMax-AI/skills

## Evidence

[S167](../sources/S167.md). No installation or runtime test was performed.
