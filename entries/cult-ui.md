---
id: "cult-ui"
title: "Cult UI"
kind: "reference"
summary: "shadcn registry of animated React components and niche interface treatments."
tags: ["resources", "components", "animation", "shadcn", "react"]
aliases: ["cult-ui.com"]
status: "researched"
source_ids: ["S091", "S115", "S117", "S183"]
updated: "2027-01-01"
---

# Cult UI

## Purpose and verified scope

Both lists identify Cult UI. Unlike the earlier unreadable homepage check, the [primary introduction](https://www.cult-ui.com/docs) was readable on 2026-12-22: it describes a shadcn registry of React/Tailwind source, including animated controls, prompt inputs and shader heroes. This resolves the earlier identity gap; exact licenses and individual component dependencies still need review.

## Handoff and limits

Research scope is published identity and purpose, checked 2026-12-22. Earlier social captions supplied the initial research lead. Check current access, selected component dependencies, license and actual behavior before adoption. No installation, runtime test or accessibility audit was performed.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** A more idiosyncratic catalogue than Magic UI, especially AI/agent-interface pieces, plus components that pick up existing theme tokens instead of imposing their own look. Otherwise the same copy-paste model as its peers.
- **Benefit:** Useful second stop for React work when Magic UI pieces feel generic, and relevant for AI-feature interfaces. Theme-token inheritance suits dark+gold. MIT, free for commercial use; the studio says the free library is funded by its separate paid AI SDK Agents product — a credible sustainability story. ~8,220 stars but only 157 commits, suggesting bulk additions rather than steady iteration. No RTL claim found; same Arabic text-effect caveats as Magic UI. No Vue use beyond reference/porting.
- **Costs/risks:** Overlaps heavily with Magic UI/Animata/beUI — adopting several registries fragments a codebase's motion language. Some components import `next/image`/`next/link` and need swaps outside Next.js. Updates are manual re-installs.
- **Verdict:** know it exists — React contexts, particularly AI/agent UI or when a less recognisable piece is needed; not a first reach.
- **Evidence:** https://www.cult-ui.com/docs · https://www.cult-ui.com/ · https://github.com/nolly-studio/cult-ui

## Evidence

[S091](../sources/S091.md), [S115](../sources/S115.md), [S117](../sources/S117.md). Read each source for its inspection limits.

## S183 provenance

Named among six motion UI libraries in [S183](../sources/S183.md) (caption counts, e.g. component totals, are creator claims, not re-verified); duplicate listing, provenance only. The 6th library is comment-gated ("UI") and unnamed.
