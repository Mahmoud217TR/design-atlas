---
id: "gridstack"
title: "GridStack"
kind: "reference"
summary: "Drag/resize dashboard grid with Vue wrapper and full RTL; reach."
tags: ["resources", "dashboard", "vue", "layout"]
aliases: ["gridstack.js"]
status: "researched"
source_ids: ["S206"]
updated: "2027-01-01"
---

# GridStack

## Benefit analysis

Researched at primary sources 2027-01-01 ([S206](../sources/S206.md) caption).

**reach for it.** Not a chart library: the layout engine ECharts dashboards lack. Vanilla TS, zero dependencies, drag/resize/repack grid, nested grids, JSON-serialisable layouts (persist per-user dashboards in Laravel), touch support, official Vue 3 wrapper in-package. Mature: since 2014, ~9,350 stars, v14.2.0 Dec 2026, MIT. RTL is documented first-class (rtl: true/'auto', "full RTL support" v12.6.0) — strongest RTL story in the S206 set, directly relevant to Arabic admin panels. Complements [Apache ECharts](apache-echarts.md): ECharts draws widgets, GridStack arranges them. Caveat: keyboard-only move/resize is a known gap — provide a non-drag ordering fallback. https://github.com/gridstack/gridstack.js

## Evidence

[S206](../sources/S206.md). Not installed or runtime-tested; counts/prices are 2027-01-01 snapshots and churn. Paid tiers are Syria-payment-gated until proven otherwise.
