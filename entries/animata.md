---
id: "animata"
title: "Animata"
kind: "reference"
summary: "Animata component-library reference for later evaluation."
tags: ["resources", "components", "react", "animation"]
aliases: ["animata.design"]
status: "researched"
source_ids: ["S091"]
updated: "2026-12-25"
---

# Animata

## Source observation

The primary page describes copyable animated React components and advertises MIT licensing. The actual license file and individual asset exceptions were not reviewed.

## Adaptation and constraints

Inspect the current component documentation, exact dependencies, accessibility states and license before choosing it. Marketing statements and source-page descriptions are not a code audit. No installation was performed.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** An app-UI-first angle peers under-serve: widgets, inputs, navigation, loading states, and charts for inside a product, not only hero effects. Foregrounds accessibility (keyboard focus, screen-reader labels, reduced-motion fallbacks) in the copied code — its own claim, not independently audited here.
- **Benefit:** Most relevant of its group to business-platform work *if* a project is React (or Inertia+React): motion polish for dashboards/forms rather than marketing gloss. Laravel+Vue: reference/porting. MIT, free, maintained by a product studio (codse); ~3,099 stars, 462 commits, 19 releases. No RTL claim found; chart/widget directionality in Arabic needs per-component checking.
- **Costs/risks:** Requires React 19 + Tailwind v4; some components pull Motion/Lucide. Copied code is owned code. Smaller community than Magic UI.
- **Verdict:** reach for it — React product/dashboard UI; reference-only for Vue.
- **Evidence:** https://www.animata.design/ · https://github.com/codse/animata

## Evidence

[S091](../sources/S091.md). Read the source records for inspection scope and unfinished extraction.


## Project link

[Animata](https://animata.design/). Primary page text checked on 2026-12-20. License verification and working component review remain pending.
