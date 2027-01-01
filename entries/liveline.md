---
id: "liveline"
title: "Liveline"
kind: "reference"
summary: "React real-time canvas line/candle charts, pre-1.0; know it."
tags: ["resources", "react", "charts", "dashboard"]
aliases: ["liveline"]
status: "researched"
source_ids: ["S206"]
updated: "2027-01-01"
---

# Liveline

## Benefit analysis

Researched at primary sources 2027-01-01 ([S206](../sources/S206.md) caption).

**know it exists.** Canvas real-time line/multi-series/candlestick for React ≥18, 60fps interpolation between ticks, dark default theme, palette from one accent (gold on dark is trivial), MIT. Caption "live numbers" accurate but narrow: scrolling time window, not a general chart lib. Pre-1.0 (0.0.7, no releases, created Feb 2026) — API may move. React-only, no Vue wrapper; time axis LTR, Arabic only via formatValue. Beats [Apache ECharts](apache-echarts.md) only for buttery React live tick/candle motion; in Vue, port the idea (canvas + lerp) or stay on ECharts. https://github.com/benjitaylor/liveline

## Evidence

[S206](../sources/S206.md). Not installed or runtime-tested; counts/prices are 2027-01-01 snapshots and churn. Paid tiers are Syria-payment-gated until proven otherwise.
