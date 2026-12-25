---
id: "nlux"
title: "NLUX"
kind: "reference"
summary: "Single-component conversational UI (AiChat) with adapters for any LLM backend; React and vanilla core, no Vue package."
tags: ["resources", "components", "react", "ai", "chat"]
aliases: ["docs.nlkit.com/nlux", "nlkitai/nlux"]
status: "researched"
source_ids: ["S161"]
updated: "2026-12-25"
---

# NLUX

## Purpose and verified scope

Caption-named in [S161](../sources/S161.md) as "open-source conversational UI for any AI backend"; primary repo checked 2026-12-25: any backend does not mean any framework — React plus vanilla core, no Vue package. MPL-2.0 with custom restrictions (no AI-training datasets, no code-translation tools). ~1.39k stars, last push 14 Oct 2026, one maintainer.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Fastest path to a working chat widget against an arbitrary endpoint, with adapters instead of bespoke streaming code.
- **Benefit:** Least design control in its group; theming fight for dark+gold and RTL, and no Vue package for the primary stack. Existing Board UI patterns likely serve better.
- **Costs/risks:** Restrictive licence terms, single maintainer, slowing cadence. No RTL documentation; prebuilt surface means an Arabic spike is mandatory.
- **Verdict:** noise for Marlo's stack — know it only as a quick-widget fallback.
- **Evidence:** https://github.com/nlkitai/nlux · https://docs.nlkit.com/nlux

## Related

[assistant-ui](assistant-ui.md), [CopilotKit](copilotkit.md).

## Evidence

[S161](../sources/S161.md). No installation or runtime test was performed.
