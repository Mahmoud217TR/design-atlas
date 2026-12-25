---
id: "copilotkit"
title: "CopilotKit"
kind: "reference"
summary: "In-app AI copilot and generative-UI runtime with official React, Angular, Vue and React Native support."
tags: ["resources", "ai", "chat", "vue", "react", "components"]
aliases: ["copilotkit.ai", "@copilotkit/vue"]
status: "researched"
source_ids: ["S161"]
updated: "2026-12-25"
---

# CopilotKit

## Purpose and verified scope

Caption-named in [S161](../sources/S161.md) as React-only; primary docs checked 2026-12-25 show official Vue (@copilotkit/vue), Angular and RN support, which the caption understates. Agent renders your components, shared state, frontend tools, human-in-the-loop, AG-UI protocol. SDK+AG-UI MIT; Intelligence free to 1k interactions/mo, $49/mo at 10k; production self-hosting is paid. ~39k stars, near-weekly releases. Requires a Node Copilot Runtime — Laravel needs a Node sidecar or an AG-UI endpoint. A Nov 2026 high-severity advisory was fixed in 1.90.1; keep updated.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** The only production-grade Vue in-app copilot in its group: generative UI inside an existing Laravel+Vue platform, not just a chat page.
- **Benefit:** Directly relevant to adding an assistant inside QIT-style platforms. Free tier covers evaluation; budget for runtime hosting in production.
- **Costs/risks:** Node runtime beside Laravel is operational weight; prebuilt surfaces are an RTL/theming risk — verify Arabic and mixed-direction content before committing. Funding figures in secondary sources are unverified.
- **Verdict:** reach for it for Vue/React in-app copilot and generative UI, with the runtime caveat.
- **Evidence:** https://docs.copilotkit.ai/vue · https://github.com/CopilotKit/CopilotKit

## Related

[OpenUI](openui.md), [assistant-ui](assistant-ui.md).

## Evidence

[S161](../sources/S161.md). No installation or runtime test was performed.
