---
id: "frontend-slides"
title: "Frontend Slides"
kind: "reference"
summary: "Agent skill generating animated single-file HTML decks with PPTX import and PDF export."
tags: ["resources", "ai", "design-tools", "presentation"]
aliases: ["zarazhangrui/frontend-slides"]
status: "researched"
source_ids: ["S167"]
updated: "2026-12-29"
---

# Frontend Slides

## Purpose and verified scope

Slide 9 of [S167](../sources/S167.md). Checked 2026-12-29: MIT, 35,274 stars live, created 2026-01-28, HEAD dated 2026-06-23 (about six months quiet, not archived — pin it). Install via plugin marketplace or manual copy into `~/.claude/skills/`; core SKILL.md works with other agents. Single-file zero-dependency HTML at fixed 1920×1080, three style previews, 12 presets plus 34 bold templates. The slide's "export PPTX" claim is reversed: it is PPTX **import** (`extract-pptx.py` → HTML); outputs are a hosted URL or static PDF via screenshots, animation lost. No PPTX out.

## Benefit analysis

- **What it adds:** A real gap in the atlas — animated decks, where [Claude Shorts](claude-shorts.md) makes vertical video and [Visualize](visualize.md) makes interactive explainers.
- **Benefit:** Portfolio/client decks in Marlo's own stack-free HTML, dark presets available, free.
- **Costs/risks:** RTL/Arabic undocumented; Latin display presets need explicit `dir`, font and bidi work before Arabic decks. Quiet maintenance — pin a commit.
- **Verdict:** reach for it, narrowly — on deck demand, not as a standing install.
- **Evidence:** https://github.com/zarazhangrui/frontend-slides

## Evidence

[S167](../sources/S167.md). No installation or runtime test was performed.
