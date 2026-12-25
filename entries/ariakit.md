---
id: "ariakit"
title: "Ariakit"
kind: "reference"
summary: "Source account for menu and CSS demonstrations."
tags: ["resources", "accessibility", "components"]
aliases: ["Ariakit Recipes"]
status: "researched"
source_ids: ["S007", "S010", "S026", "S099"]
updated: "2026-12-25"
---

# Ariakit

## What it does

Identity was visible in a source caption or on-screen list. Before using it, resolve the official project, intended use, supported stack, license and current documentation. No installation or evaluation has been performed.

## Apply it

Use as a research lead when the task needs this resource category; resolve its official identity before recommending it. This record catalogs a reference rather than teaching an interaction.

## Constraints

Source popularity, star counts and marketing claims were not verified. Similar names can identify unrelated projects; do not invent a repository URL.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Accessibility correctness as the product: keyboard interaction, focus management, and ARIA wiring done to spec, with unusual compositional flexibility. Versus Radix/Base UI, its edge is the store-based API and depth of ARIA fidelity, not breadth or styling.
- **Benefit:** No direct use — React-only, no Vue package (Solid/Tailwind packages are experimental). The benefit is as a **reference for how accessible behavior should work** when he builds or judges Vue equivalents (Reka UI fills this role in his stack). Its docs/examples are a quality bar for combobox/menu/dialog behavior. RTL placement handling appears delegated to Floating UI rather than built in (secondary source; unverified from primary docs).
- **Costs/risks:** Still 0.x versioning after years — breaking changes possible in minor releases. Narrow catalog (no slider/switch/toast/date picker per secondary review). Adopting it would mean adopting React for it, which inverts his stack for no benefit.
- **Verdict:** know it exists — consult as the accessibility reference; build with Reka UI in Vue.
- **Evidence:** https://ariakit.com/guide/getting-started · https://ariakit.com/components · https://github.com/ariakit/ariakit

## Evidence and next research

[S007](../sources/S007.md), [S010](../sources/S010.md), [S026](../sources/S026.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The same creator account identifies these navigation studies as work for Ariakit Recipes. Two sampled frames show an edge marker and a connected nested guide; seven other advertised variants and recipe code remain uninspected.

Evidence: [S099](../sources/S099.md). These observations do not verify code, timing or production behavior.
