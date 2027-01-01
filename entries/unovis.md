---
id: "unovis"
title: "Unovis"
kind: "reference"
summary: "Modular Vue/React data-viz framework; reach scoped for Vue dashboards."
tags: ["resources", "charts", "dashboard", "vue"]
aliases: ["@unovis/vue"]
status: "researched"
source_ids: ["S206"]
updated: "2027-01-01"
---

# Unovis

## Benefit analysis

Researched at primary sources 2027-01-01 ([S206](../sources/S206.md) caption).

**reach for it, scoped (Vue component-style charts).** Caption "flow charts" is wrong/narrow: F5's Apache-2.0 modular framework covers XY charts, donut/treemap/heatmap, maps, Sankey and network graphs. Key fact: official @unovis/vue (Vue 3), tree-shakable, CSS-variable dark theme (dark+gold without a JS theme object), actively developed (1.9.0 Dec 2026); shadcn-vue charts build on it. Beats [Apache ECharts](apache-echarts.md) when a Vue dashboard wants composable charts, smaller bundle, or Sankey/network in Vue; ECharts wins on breadth, transforms, candlestick/geo, maturity — running both engines in one app is the real cost, pick per project. RTL mirroring undocumented; Y axis can sit right, Arabic numerals via formatters — prototype first. https://unovis.dev/

## Evidence

[S206](../sources/S206.md). Not installed or runtime-tested; counts/prices are 2027-01-01 snapshots and churn. Paid tiers are Syria-payment-gated until proven otherwise.
