---
id: "tactile-ui"
title: "Tactile UI"
kind: "reference"
summary: "Hardware-skeuomorphic interface objects (knobs, odometers, gauges, switches) in framework-agnostic vanilla JS/CSS."
tags: ["resources", "components", "animation", "vue", "visual-style"]
aliases: ["tactileui.dev"]
status: "researched"
source_ids: ["S160"]
updated: "2026-12-25"
---

# Tactile UI

## Purpose and verified scope

Caption-named in [S160](../sources/S160.md); primary site/repo checked 2026-12-25. 46 objects / 60 blocks / 28 templates in vanilla JS ES modules + CSS, zero dependencies, with React/Vue/Svelte wrappers and custom elements; keyboard/touch/reduced-motion/WCAG 2.2 AA claimed. 6 pieces MIT with no account (incl. Odometer, also npm tactile-odometer); 62 account-free pieces are personal-use only — a licence trap for client work. Founder Pass $99 once (to 31 Dec 2026), then $129/$199; one person, unlimited projects. Launched ~Oct 2026, single maker. **Name collision:** not the S122 "Tactile UI collection — The Kitchen", which resolved to [dqnamo Lab](dqnamo-lab.md) — same name, different product.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** A physical-instrument visual language (Braun/Rams lineage) nobody else in the atlas offers, and the only one of its reel group that drops into Vue/Laravel directly instead of needing a React port.
- **Benefit:** The 6 MIT pieces are usable today for free (odometer stats, machined footer, FAQ index); graphite/brass fits dark+gold. Full library at $99–199 conflicts with free preference, and the style is all-or-nothing — one skeuomorphic piece in a flat business platform reads as a gimmick.
- **Costs/risks:** Paid core, single-person licence, young project, skeuomorphism fights dense data UI. No RTL claim; controls are mostly direction-agnostic, odometer uses Intl.NumberFormat (Arabic-Indic numerals plausible, unverified); check Latin numeral font and engraved labels against Arabic text.
- **Verdict:** reach for it, scoped — free MIT pieces in Vue/Laravel; Pass only if a project commits to the instrument language.
- **Evidence:** https://tactileui.dev/ · https://tactileui.dev/pricing · https://tactileui.dev/licence · https://github.com/cipriantitire/tactile-ui-free

## Related

[dqnamo Lab](dqnamo-lab.md) (same-name, different product), [OrbUI](orbui.md), [Motion Brew](motion-brew.md).

## Evidence

[S160](../sources/S160.md). No installation or runtime test was performed.
