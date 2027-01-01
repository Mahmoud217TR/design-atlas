---
id: "anime-js"
title: "Anime.js"
kind: "reference"
summary: "Lightweight framework-agnostic animation engine with modular imports and a visual editor."
tags: ["resources", "animation", "frontend", "vue", "scroll"]
aliases: ["animejs.com"]
status: "researched"
source_ids: ["S137", "S203"]
updated: "2027-01-01"
---

# Anime.js

## Purpose and verified scope

Named on screen in [S137](../sources/S137.md) with its domain. Primary site, docs and repository checked 2026-12-25: an MIT-licensed ES-module animation engine (timeline, stagger, scroll, SVG, text splitting) that drops into Vue, React or Blade without an adapter, including a built-in Three.js adapter.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Portability — the same timeline/stagger/scroll engine in Vue/Blade/React, where [Motion](motion.md), [React Bits](react-bits.md) and [Magic UI](magic-ui.md) live in the React ecosystem. Against [GSAP](gsap.md), its direct overlap, it offers MIT licensing without commercial ambiguity, import-only-what-you-use modules, a [Three.js](three-js.md) adapter, and a visual editor that writes edits back into source.
- **Benefit:** First-choice animation engine for Vue/Blade pages and a credible GSAP alternative; keep Motion for React mount/unmount/layout animation. Palette-neutral: it animates a dark-and-gold scheme, supplies none. Library is free; advanced Editor Kit seats are paid, exact price unverified at check — plan on the free editor only.
- **Costs/risks:** Breaking-change cadence across major versions — pin an exact version. Single-author, sponsor-funded maintenance. Character-level text splitting wraps each character in its own span, which breaks Arabic letter joining: use line/word granularity for Arabic and avoid scramble effects; transform direction in RTL is yours to handle. No official RTL guidance found.
- **Verdict:** reach for it, scoped — Vue/Blade motion; pin exact version, never char-split Arabic.
- **Evidence:** https://animejs.com/ · https://github.com/juliangarnier/anime

## Evidence

[S137](../sources/S137.md). No installation or runtime test was performed.

## January 1 source variation

[S203](../sources/S203.md) (@saad.b.ai) lists this among 8 links to give Claude before building, with the advice to pick one hero moment and keep the rest calm — provenance only, verdict unchanged. Guide comment-gated ("MOTION"), not requested.
