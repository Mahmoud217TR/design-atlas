---
id: "astryx"
title: "Astryx"
kind: "reference"
summary: "Meta's beta React design system with an agent-oriented CLI and versioned tokens, themes and templates."
tags: ["resources", "react", "components", "design-systems", "ai"]
aliases: ["astryx.atmeta.com", "meta/astryx"]
status: "researched"
source_ids: ["S149"]
updated: "2026-12-25"
---

# Astryx

## Purpose and verified scope

Named in [S149](../sources/S149.md) with install commands that match official docs exactly. Identity verified 2026-12-25: real and official Meta (`meta/astryx`, astryx.atmeta.com), MIT, React 19+ with StyleX underneath, marked beta on a 0.7.x line with near-daily releases. Caution: unscoped `astryx` on npm is an unrelated package; always use `@astryxdesign/*`.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** A complete, internally battle-tested system whose docs, tokens, templates and upgrade codemods are one versioned whole an agent can query through the CLI instead of guessing props — the differentiator against [shadcn/ui](shadcn-ui.md) and [coss ui](coss-ui.md) copy-own components.
- **Benefit:** Zero for Laravel+Vue. For a future React 19 product or client dashboard it is a credible free, MIT alternative base; warm/dark themes sit closer to dark-and-gold than neutral defaults.
- **Costs/risks:** Beta churn: pin exact versions, budget codemod runs, React 19 floor, StyleX is another styling system, internal-first governance. RTL support unverified in docs checked — prototype Arabic with dir=rtl before any adoption.
- **Verdict:** know it exists — revisit at 1.0 or for an actual React 19 product; do not adopt mid-beta for client delivery.
- **Evidence:** https://astryx.atmeta.com/docs/getting-started · https://github.com/meta/astryx

## Evidence

[S149](../sources/S149.md). No installation or runtime test was performed.
