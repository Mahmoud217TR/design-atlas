---
id: "arc-ui"
title: "Arc UI (uiarc.dev)"
kind: "reference"
summary: "React component registry and blocks with agent-facing docs and MCP."
tags: ["resources", "react", "components", "animation", "ai", "design-systems"]
aliases: ["uiarc.dev", "Arc UI React"]
status: "researched"
source_ids: ["S129", "S180"]
updated: "2027-01-01"
---

# Arc UI (uiarc.dev)

## Scope and evidence

The caption describes an AI-agent-installable component library. The matching uiarc.dev introduction describes React components with motion, CSS modules, Markdown documentation and MCP. Its license distinguishes free MIT source from proprietary Pro source. Do not confuse this with the separately named Lit-based Arc Radiant Components.

## Handoff

Select individual components only with stack fit and usage rights. The free registry is different from Pro licensing; no automatic agent install or Vue compatibility is promised.

## References

- [Introduction](https://uiarc.dev/docs/introduction)
- [License](https://uiarc.dev/license)
- [AI integration](https://uiarc.dev/docs/ai)

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Less than catalog size suggests. Its own docs concede shadcn/ui is the broader base and Magic UI closest in spirit. Genuine edges: motion and keyboard/reduced-motion behaviour finished per component, plain CSS modules (works without Tailwind), unusually thorough per-item docs (when to use/not, accessibility, Markdown for agents). Otherwise heavy overlap with shadcn + a motion library.
- **Benefit:** Credible free React app-UI set if he wants motion without Tailwind; token foundation adapts to dark+gold. Nothing for Vue/Laravel. RTL evidence spotty — individual components mention RTL-aware arrow keys, no system-level RTL guide found — unverified for Arabic dashboards.
- **Costs/risks:** New and small (repo Sep 2026, ~1.6k stars, 38 commits), already on a v2 redesign with v1 frozen — churn demonstrated. Requires React 19 + TypeScript + Radix-style `components.json`. Showpieces and complete blocks Pro-gated; free set more ordinary than homepage implies.
- **Verdict:** know it exists — React projects wanting motion-rich components without Tailwind; not a reason to switch bases, not for Vue.
- **Evidence:** https://uiarc.dev/docs/introduction · https://github.com/kuratlielia/uiarc · https://uiarc.dev/llms.txt

## Evidence

[S129](../sources/S129.md). No complete audiovisual review or runtime test was performed.

## S180 provenance

Named UIARC in [S180](../sources/S180.md); duplicate of this entry, provenance only. Existing know-it-exists verdict stands.
