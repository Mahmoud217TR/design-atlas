---
id: "board-ui"
title: "BoardUI"
kind: "reference"
summary: "React design-system reference for dashboards, charts and agent interfaces."
tags: ["resources", "components", "react", "design-systems", "dashboard", "charts", "ai"]
aliases: ["boardui.com", "Board UI"]
status: "researched"
source_ids: ["S105", "S129", "S209"]
updated: "2027-01-01"
---

# BoardUI

## Scope and evidence

The owner-selected slide shows BoardUI with a healthcare-oriented dashboard preview. The live primary page describes a React design system for agent interfaces and also presents charts, data tables, token/Figma resources and free/Pro entry points. Its current positioning is broader than the healthcare screenshot.

## Evaluate later

Study dashboard density, component states and token consistency before choosing components. Verify the exact package and dependencies for the intended stack; do not infer that a screenshot or a free entry point grants rights to all templates.

Identity and the narrow primary-page descriptions above were checked on 2026-12-21. No complete animation review, source-code audit, license verification, installation or compatibility test was performed. The evaluation prompts are suggested next steps.

## References

- [Project page](https://www.boardui.com/). Read as primary page text; live component behavior was not exercised.
- [S105](../sources/S105.md), [carousel slide 3](https://www.instagram.com/p/DgmsSK_CNEh/?img_index=3). The social creator is a curator, not established as the author of the resource.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Two real differentiators over shadcn/ui or coss ui: (1) agent-UI parts (composer, thinking states, task lists, research trails, usage limits) in the same system as dashboard furniture, on React Aria rather than Radix; (2) first-class documented RTL — a `DirectionProvider` syncing CSS direction, React Aria keyboard navigation, calendars, and portals, with live Arabic/Hebrew examples.
- **Benefit:** Strongest Arabic/RTL story in this batch, mapping directly onto multilingual business-platform work — if that work is React. For Laravel+Vue, patterns to port only. Free MIT tier substantial enough to evaluate at zero cost; token-based dark mode suits dark+gold. MCP/agent rules suit AI-assisted workflow.
- **Costs/risks:** Very young (repo Sep 2026, ~1.7k stars); public repo generated from private source, takes no PRs. Pro expensive for his budget ($179/yr updates, $249 lifetime, $449 team) and the most distinctive pieces sit behind it. Copy-in source means manual-merge upgrades, painful after RTL customisations.
- **Verdict:** reach for it — React dashboards/agent UIs, especially Arabic/RTL, starting free; noise for Vue/Laravel builds.
- **Evidence:** https://www.boardui.com/ · https://www.boardui.com/rtl · https://www.boardui.com/blog/react-design-system-for-agentic-products · https://github.com/BoardUI/boardui

## Related concepts

[Component documentation](component-documentation.md), [Semantic design tokens](semantic-design-tokens.md), [Responsive data tables](responsive-data-tables.md).

## December 24 source variation

Caption recommends it as a dashboard resource and mentions free and Pro access. Existing BoardUI entry already records the React dashboard focus, so no duplicate entry or hard-coded counts.

Evidence: [S129](../sources/S129.md). No new runtime verification is claimed.

## January 1 source variation

[S209](../sources/S209.md) (@dailywebdesign by @suraj.dsgn, "Best UI Resources for Modern Interfaces") lists this (React design system for finance; slide claims 105 components incl. 19 charts, Canvas early access, Pro — small-print claims unverified) — provenance only, verdict unchanged. MVP guide comment-gated ("PROMPTS"), not requested.
