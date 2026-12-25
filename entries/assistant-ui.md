---
id: "assistant-ui"
title: "assistant-ui"
kind: "reference"
summary: "Headless React chat primitives with a runtime owning streaming, branching, retries, attachments and tool approvals."
tags: ["resources", "components", "react", "ai", "chat"]
aliases: ["assistant-ui.com"]
status: "researched"
source_ids: ["S161"]
updated: "2026-12-25"
---

# assistant-ui

## Purpose and verified scope

Caption-named in [S161](../sources/S161.md); primary repo/docs checked 2026-12-25. MIT, ~13.8k stars, YC W25, pre-1.0 (0.15.x churn — pin versions). React first-class; Vue bindings are an early 0.0.x preview (voice/mentions/modal React-only, AI SDK runtime pulls a React dependency). Assistant Cloud free to 200 MAU. Adapters for AI SDK/LangGraph/Mastra/AG-UI/custom.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** The only state-owning composable primitives in its group: branching, retries, attachments, tool rendering and approvals handled by the runtime instead of rebuilt per project. Copy-in kits ([AI Elements](ai-elements.md), [prompt-kit](prompt-kit.md)) own no state.
- **Benefit:** Best RTL and dark+gold control because it is headless. Laravel path means a custom runtime adapter against a streaming endpoint — real work, not a drop-in.
- **Costs/risks:** Pre-1.0 churn; Vue preview is not production-ready. No documented Arabic/RTL — headless helps, but mixed-direction streaming text still needs a spike.
- **Verdict:** reach for it for React production chat; know/watch the Vue preview.
- **Evidence:** https://github.com/assistant-ui/assistant-ui · https://assistant-ui.com/docs/vue

## Related

[AI Elements](ai-elements.md), [CopilotKit](copilotkit.md), [OpenUI](openui.md).

## Evidence

[S161](../sources/S161.md). No installation or runtime test was performed.
