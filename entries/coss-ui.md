---
id: "coss-ui"
title: "coss ui"
kind: "reference"
summary: "Cal.com-associated React controls built with Base UI and Tailwind CSS."
tags: ["resources", "components", "react", "forms"]
aliases: ["coss.com ui"]
status: "researched"
source_ids: ["S117"]
updated: "2026-12-25"
---

# coss ui

## Purpose and evidence

Slide 4 supplies [coss.com/ui](https://coss.com/ui). Primary page text confirms React components used to build Cal.com, based on Base UI and Tailwind CSS, with source intended for customization. Accessibility and open-source statements describe the project; no component audit was performed.

## Handoff

Use this as a research candidate. Check the selected item’s current documentation, dependencies, license, access tier and accessibility before adoption. Published descriptions are not runtime verification. No installation, paid access, code export or implementation test was performed.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** The Base UI foundation done properly from scratch rather than shadcn's Radix heritage, plus primitives → particles (pre-assembled patterns) → atoms (API-integrated) layering. Versus shadcn/ui the honest delta is opinionated production defaults from a real product, not a new capability class — if happy on Radix, it adds little.
- **Benefit:** Healthiest maintenance signal in this batch: ~11.4k stars, 1,178 commits, backed by Cal.com's own product needs, fully free/MIT — fits low-cost preference exactly. Sound default base for React business platforms. Won't make a marketing site distinctive; nothing for Vue/Laravel. RTL: Base UI `DirectionProvider` re-exported, no coss-level RTL guide found — unverified; test Arabic layouts before committing.
- **Costs/risks:** Base UI younger than Radix — thinner primitive edge cases and ecosystem answers; migration from Radix/shadcn is a real rewrite of composition patterns (migration guide shipped). Legacy Origin UI snapshot has limited support. Copy-in updates manual.
- **Verdict:** reach for it — React application base, especially new projects, zero licence cost; know it exists for marketing distinctiveness, noise for Vue.
- **Evidence:** https://coss.com/ui/docs/index.md · https://coss.com/ui/docs/get-started · https://github.com/cosscom/ui

## Evidence

[S117](../sources/S117.md). Primary text checks are dated 2026-12-22 where stated.
