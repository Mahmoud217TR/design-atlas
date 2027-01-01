---
id: "lucide"
title: "Lucide"
kind: "reference"
summary: "Default open-source icon set with Vue package; reach, flip RTL manually."
tags: ["resources", "design-tools", "vue", "components"]
aliases: ["lucide.dev"]
status: "researched"
source_ids: ["S207"]
updated: "2027-01-01"
---

# Lucide

## Benefit analysis

Researched at primary sources 2027-01-01 ([S207](../sources/S207.md) caption).

**reach for it (default icon set for Vue + Blade).** Caption verified: ~2,104 icons (Nov 2026), 24×24 grid, consistent 2px stroke, ISC licence (Feather subset MIT), commercial OK. v1.0 removed brand logos (use Simple Icons) and renamed lucide-vue-next → @lucide/vue; tree-shakable, avoid DynamicIcon (pulls all icons). Critical RTL note: Lucide ships no mirroring guidance/automation — directional icons (arrows, chevrons, undo/redo, reply/forward, send, log-in/out, panels) must flip manually (rtl:-scale-x-100 or swap left/right variants); never flip play, check, clock, search, cart, logos. Bake a directional-icon wrapper/list into the design system once. https://lucide.dev

## Evidence

[S207](../sources/S207.md). Not installed or runtime-tested; counts/prices are 2027-01-01 snapshots and churn. Paid tiers are Syria-payment-gated until proven otherwise.
