---
id: "magic-ui"
title: "Magic UI"
kind: "reference"
summary: "Animated React components and effects intended to complement shadcn/ui."
tags: ["resources", "components", "react", "animation", "shadcn"]
aliases: ["magicui.design"]
status: "researched"
source_ids: ["S038", "S115", "S117", "S139", "S183"]
updated: "2027-01-01"
---

# Magic UI

## Purpose and verified scope

The caption and slide 7 identify [magicui.design](https://magicui.design/). Primary homepage text confirms React/TypeScript, Tailwind and Motion components positioned alongside shadcn/ui, with a separate PRO offering. Component count and exact licensing were not audited.

## Handoff and limits

Research scope is published identity and purpose, checked 2026-12-22. Earlier social captions supplied the initial research lead. Check current access, selected component dependencies, license and actual behavior before adoption. No installation, runtime test or accessibility audit was performed.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** The default reference point in this category — the broadest, most battle-tested set of landing-page effects among its peers, so other libraries are largely measured against it. Little that is conceptually unique; its edge is scale, polish, and adoption.
- **Benefit:** Strongest fit for React/Next.js marketing work, including a dark-and-gold site once restyled — owning the source makes that feasible. No direct use in Laravel+Vue beyond design reference or manual porting; usable as-is only if a Laravel project uses Inertia+React. MIT and free; optional paid Pro tier unnecessary. Maintenance healthy: ~24,500 GitHub stars, 1,503 commits at check. No RTL support claim found in docs checked — Arabic text-splitting/marquee effects need per-component auditing, since letter-level animation can break Arabic script joining.
- **Costs/risks:** Popularity is also the risk: unmodified pieces read as template. Effects can be heavy; each copied component is code Marlo maintains, with manual updates.
- **Verdict:** reach for it — React marketing/landing contexts; reference-only for Vue.
- **Evidence:** https://magicui.design/docs · https://github.com/magicuidesign/magicui

## Evidence

[S038](../sources/S038.md), [S115](../sources/S115.md), [S117](../sources/S117.md). Read each source for its inspection limits.

Also named in the caption list of [S139](../sources/S139.md); provenance only.

## S183 provenance

Named among six motion UI libraries in [S183](../sources/S183.md) (caption counts, e.g. component totals, are creator claims, not re-verified); duplicate listing, provenance only. The 6th library is comment-gated ("UI") and unnamed.
