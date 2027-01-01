---
id: "animate-ui"
title: "Animate UI"
kind: "reference"
summary: "Motion-powered primitives for animated React interface components."
tags: ["resources", "components", "react", "animation", "accessibility"]
aliases: ["Animate UI"]
status: "researched"
source_ids: ["S114", "S117", "S183"]
updated: "2027-01-01"
---

# Animate UI

## Purpose and evidence

Current primary introduction describes animated drop-in primitives for Radix UI, Base UI and React Aria, using Motion. This is more specific than the carousel caption about animated switches, tabs and dialogs. Current docs and the separately indexed v1 distribution describe different adoption approaches; choose docs matching the installed version.

Primary reference: [Animate UI](https://animate-ui.com/docs). Checked 2026-12-22. Research scope is identity and published description only.

## Handoff

Use this as a resource candidate, then inspect the chosen component, current stack requirements, license and access tier before adoption. No installation, runtime behavior, accessibility audit or compatibility test was performed. Keep one coherent component foundation when combining sources.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Motion at the primitive layer. Instead of animating each component by hand or adopting a showpiece-effects library, the underlying dialog/menu/tabs/accordion primitives gain consistent, interruptible, reduced-motion-aware animation. That layering — behavior and motion below, styling above — is the differentiator; no obvious Vue alternative does exactly this.
- **Benefit:** The only one of the five besides shadcn that fits his stack directly: Vue + Reka UI + shadcn-vue is precisely his component path, and it upgrades every platform UI he builds with polished micro-interactions for near-zero per-component work. Reduced-motion and keyboard behavior are handled by design, which suits business platforms. Free for commercial/client work.
- **Costs/risks:** Commons Clause forbids bundling the components into a kit/template for sale — fine for client work, a constraint if he ever sells a starter. Adds Motion as a dependency and animation weight; taste still required so platforms don't feel over-animated. Smaller project than shadcn — maintenance continuity is a real, if modest, risk; the import-swap design limits lock-in because reverting is an import change.
- **Verdict:** reach for it — pair with shadcn-vue when a Vue platform UI needs to feel finished; verify RTL behavior on menus/popovers in the first real use (unverified here).
- **Evidence:** https://animate-ui.com/docs/vue · https://animate-ui.com/docs/changelog · https://github.com/imskyleen/animate-ui

## Evidence

[S114](../sources/S114.md). Caption claims and primary-page findings are distinguished above.

## December 22 intake

Slide 6 names animate-ui.com and describes animated primitive imports for Radix, Base UI and React Aria. This matches the current primary-documentation direction already recorded from S114; retained as provenance without creating another resource.

Evidence: [S117](../sources/S117.md).

## S183 provenance

Named among six motion UI libraries in [S183](../sources/S183.md) (caption counts, e.g. component totals, are creator claims, not re-verified); duplicate listing, provenance only. The 6th library is comment-gated ("UI") and unnamed.
