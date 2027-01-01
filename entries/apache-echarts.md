---
id: "apache-echarts"
title: "Apache ECharts"
kind: "reference"
summary: "Framework-agnostic JavaScript chart engine with 20+ chart types and dataset transforms."
tags: ["resources", "charts", "dashboard", "data-display", "frontend", "vue"]
aliases: ["echarts.apache.org", "ECharts"]
status: "researched"
source_ids: ["S137", "S206"]
updated: "2027-01-01"
---

# Apache ECharts

## Purpose and verified scope

Named on screen in [S137](../sources/S137.md) with its domain. Primary site and repository checked 2026-12-25: an Apache-2.0 JavaScript visualization library (canvas/SVG, modular imports, a listed vue-echarts extension). The reel's "any chart" framing is hyperbole; the project itself claims 20+ chart types plus composable components.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** The engine layer under chart kits such as [EvilCharts](evilcharts.md), usable directly in Vue/Blade, plus chart families kits do not reach — maps, graph, sankey, candlestick, heatmap, treemap — and dataset transforms (filter, cluster, regression). That is a genuine add for Laravel analytics.
- **Benefit:** Default chart engine for data-heavy Vue/Laravel admin and dashboards; free including commercial use, mature and actively released (6.1 current at check). Version 6 token theming makes a dark-and-gold custom theme first-class. Skip it for a single decorative marketing chart, where a kit is less code and bundle.
- **Costs/risks:** Pin 6.1.0 or later (a lines-series tooltip XSS was fixed there); v6 default theme/layout breaks from v5, so older tutorials may mismatch; extensions are separately maintained; imperative init/resize/dispose lifecycle and bundle size are yours — use modular imports. An Arabic locale exists (since 5.5.0, registered explicitly) but automatic RTL mirroring of axes/legend/tooltip is unproven — prototype an Arabic chart before standardising.
- **Verdict:** reach for it, scoped — data-heavy dashboards, with modular imports, explicit Arabic locale and an RTL prototype first.
- **Evidence:** https://echarts.apache.org/en/index.html · https://github.com/apache/echarts/

## Evidence

[S137](../sources/S137.md). No installation or runtime test was performed; vendor performance figures are untested here.

## January 1 comparison note

[S206](../sources/S206.md) 8-library chart roundup researched 2027-01-01: ECharts remains the Vue default; complements are [GridStack](gridstack.md) (arranging widgets, full RTL) and [Unovis](unovis.md) (component-style Vue charts, CSS-var theming); [COBE](cobe.md) for hero globes; React-only set ([Liveline](liveline.md), [Tremor](tremor.md), [EvilCharts](evilcharts.md), [React Activity Calendar](react-activity-calendar.md)) and heavy [deck.gl](deck-gl.md) are know-it-exists for Vue work. Caption "all eight open source and free" verified for code (MIT/Apache-2.0) with basemap-tile, map-asset, copy-in-maintenance and pre-1.0 caveats.
