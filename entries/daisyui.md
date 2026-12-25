---
id: "daisyui"
title: "daisyUI"
kind: "reference"
summary: "Pure-CSS semantic component classes and themes as a Tailwind CSS plugin; framework-agnostic, no JavaScript."
tags: ["resources", "components", "css", "theme", "design-systems", "vue", "dashboard"]
aliases: ["daisyui.com"]
status: "researched"
source_ids: ["S140"]
updated: "2026-12-25"
---

# daisyUI

## Purpose and verified scope

Captured on screen in [S140](../sources/S140.md) through its documentation. Primary site and repository checked 2026-12-25: a MIT-licensed Tailwind CSS plugin (v5 for Tailwind CSS 4) providing semantic class names and CSS-variable themes, documented for Blade/Livewire/Inertia and Vue/Vite. It ships no JavaScript and has zero dependencies. Its official MCP server (Blueprint) and store templates are separate paid products; the library itself is complete and free.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** The first atlas resource serving the actual Laravel+Vue stack directly: one component vocabulary across Blade and Vue surfaces, where the React kits ([shadcn/ui](shadcn-ui.md), [Magic UI](magic-ui.md), [React Bits](react-bits.md)) cannot go. Against hand-rolled utilities it gives shorter, scannable markup and a theme-token system — define one dark-and-gold theme and every component follows, switchable at runtime.
- **Benefit:** Default semantic layer for Tailwind 4 admin, dashboard, auth/forms, internal tools and fast MVPs — exactly where bespoke design effort is wasted. Strongest RTL story in the atlas: logical CSS properties, runtime RTL with `dir="rtl"` and no configuration (your own classes still need logical utilities). Mature and active (since 2020; v5.8.3 in November 2026).
- **Costs/risks:** CSS-only means behaviour is yours — focus trapping, keyboard navigation and combobox/menu semantics need Vue/Livewire/Alpine code and testing; it is not an accessible-primitives library. Default look reads generic on a distinctive marketing hero. v5 requires Tailwind 4; pin exact version, major upgrades rename classes. Skip the paid templates/Blueprint unless a specific dashboard saves real days.
- **Verdict:** reach for it, scoped — Laravel/Vue + Tailwind 4 app UI, custom dark-and-gold theme from day one, logical utilities, `dir="rtl"` test pass, own the JS behaviour.
- **Evidence:** https://daisyui.com/ · https://github.com/saadeghi/daisyui

## Evidence

[S140](../sources/S140.md). No installation or runtime test was performed; per-component RTL/accessibility spot-checks remain before standardising.
