---
id: "evilcharts"
title: "EvilCharts"
kind: "reference"
summary: "Animated visualizations for React/shadcn built on Recharts or Apache ECharts."
tags: ["resources", "react", "charts", "dashboard", "animation", "components"]
aliases: ["Evil Charts"]
status: "researched"
source_ids: ["S129", "S206"]
updated: "2027-01-01"
---

# EvilCharts

## Scope and evidence

Caption suggests animated chart components. Primary docs describe React, shadcn, Recharts and an ECharts option; the GitHub project lists MIT.

## Handoff

For Vue, treat styles as inspiration or use a suitable Vue chart adapter rather than copying JSX. Preserve data correctness, accessible summaries, scale/labels and useful static views. Choose renderer by actual chart density and profiling.

## References

- [Docs](https://evilcharts.com/docs)
- [Repository](https://github.com/legions-developer/evilcharts)

## Evidence

[S129](../sources/S129.md). No complete audiovisual review or runtime test was performed.

## Benefit analysis update (2027-01-01)

Researched again for [S206](../sources/S206.md): 9 chart families (area, line, bar, composed, radar, pie, radial, sankey, heatmap), each in two engines behind one API — Recharts (SVG) or Apache ECharts (canvas/SVG) — installed per-chart via shadcn CLI, Motion entrances, hatched/gradient fills, per-theme colours. MIT, ~3,413 stars, no tagged releases (copy-in: you own maintenance). **Verdict: know it exists.** Beats plain [Apache ECharts](apache-echarts.md) only in React/shadcn when the chart must look designed out of the box; in Vue it beats nothing (JSX). Its transferable lesson is styling recipes (gradients, hatching, glow) applied to his own ECharts options. RTL undocumented; ECharts variant inherits ECharts' Arabic-locale-but-unproven-mirroring status. Not installed or runtime-tested.
