---
id: "motion-brew"
title: "Motion Brew"
kind: "reference"
summary: "Free MIT React product-surface cards and micro-interactions, one self-contained file per component."
tags: ["resources", "components", "animation", "react", "microinteraction"]
aliases: ["motion-brew.com"]
status: "researched"
source_ids: ["S160"]
updated: "2026-12-25"
---

# Motion Brew

## Purpose and verified scope

Caption-named in [S160](../sources/S160.md); primary site/repo checked 2026-12-25. ~100 micro-interactions as single self-contained .tsx files, installable by curl/npm/no-key MCP, per-component AI prompt. React 18/19, Tailwind v4, mostly Motion. Entirely free MIT, no Pro tier. Repo 2026-11-23, ~26 stars, single maintainer; counts drift (100–102).

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Finished product-surface cards/controls (payment, billing, booking, auth, dashboard) versus [Magic UI](magic-ui.md) landing effects and [Bencho](bencho.md) showcase moments; lowest adoption friction of its group (single-file, agent-installable).
- **Benefit:** Free/MIT and a good dashboard-taste reference; React-only means porting for Vue. Predominantly white/light cards with no dark-mode system found — dark+gold means hand-recolouring each file.
- **Costs/risks:** Single maintainer, bulk-dump commits, overlap with existing libraries invites inconsistency; swap sample photos before shipping. Letter-level text effects break Arabic joining; no RTL claim.
- **Verdict:** know it exists — free React product cards; reference/porting source for Vue.
- **Evidence:** https://motion-brew.com/ · https://github.com/easiblu/motion-brew-components

## Related

[beUI](beui.md), [Bencho](bencho.md), [Tactile UI](tactile-ui.md).

## Evidence

[S160](../sources/S160.md). No installation or runtime test was performed.
