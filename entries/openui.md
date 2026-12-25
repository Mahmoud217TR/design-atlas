---
id: "openui"
title: "OpenUI (Thesys)"
kind: "reference"
summary: "Generative-UI standard/runtime: the model streams OpenUI Lang and registered components render progressively, incl. Vue."
tags: ["resources", "ai", "chat", "vue", "react", "components"]
aliases: ["openui.com", "thesysdev/openui"]
status: "researched"
source_ids: ["S161"]
updated: "2026-12-25"
---

# OpenUI (Thesys)

## Purpose and verified scope

Caption-named in [S161](../sources/S161.md); primary repo/docs checked 2026-12-25. Core plus React/Vue/Svelte/Angular/SwiftUI/Compose renderers; Vue 1.3 parity reached 7 Dec 2026, renderer only — bring your own components and chat shell. MIT, free/self-host, optional Cloud. ~19–24k stars, very active, open-sourced Mar 2026 from production C1. Token-saving claim (≤67% vs JSON) is a maintainer benchmark, unverified.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Generative UI that fits Vue+Laravel: Laravel streams text, your own dark+gold/RTL components render it, with an allowlist and Zod-generated prompt constraining what the model can emit. [CopilotKit](copilotkit.md) is the heavier in-app alternative.
- **Benefit:** Best Vue+Laravel generative-UI fit in its group and free/MIT; RTL control stays with your components.
- **Costs/risks:** "Open standard" is positioning in a format war (AG-UI/A2UI/json-render); model reliability at emitting the language and format churn are the real risks. No Arabic-specific documentation — your components carry RTL.
- **Verdict:** reach for it for generative UI in Vue/Laravel; know the standard war around it.
- **Evidence:** https://github.com/thesysdev/openui · https://openui.com/docs/surfaces/vue

## Related

[CopilotKit](copilotkit.md), [assistant-ui](assistant-ui.md).

## Evidence

[S161](../sources/S161.md). No installation or runtime test was performed.
