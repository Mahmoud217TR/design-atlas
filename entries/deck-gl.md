---
id: "deck-gl"
title: "deck.gl"
kind: "reference"
summary: "GPU large-dataset geo visualisation; know it, big geo data only."
tags: ["resources", "charts", "dashboard"]
aliases: ["deck.gl"]
status: "researched"
source_ids: ["S206"]
updated: "2027-01-01"
---

# deck.gl

## Benefit analysis

Researched at primary sources 2027-01-01 ([S206](../sources/S206.md) caption).

**know it exists (reach only for genuinely large geospatial data).** Caption "3D maps" undersells: vis.gl/OpenJS GPU visualisation framework (MIT, ~14,974 stars, v10 Dec 2026 WebGPU-default), layers over map/globe/orthographic views. Pure-JS flavour works in Vue imperatively. Costs: heavy bundle (~147KB compressed minimal, v10 heavier) and a basemap — Mapbox tiles are metered/paid, MapLibre + free tiles avoids that (attribution required), so "free" needs the caveat. No RTL docs; Arabic labels depend on basemap style, TextLayer Arabic shaping unproven. Beats [Apache ECharts](apache-echarts.md) at 100k+ points/arcs/hexbins/trips; for a few hundred Laravel markers it is heavy noise. https://deck.gl/

## Evidence

[S206](../sources/S206.md). Not installed or runtime-tested; counts/prices are 2027-01-01 snapshots and churn. Paid tiers are Syria-payment-gated until proven otherwise.
