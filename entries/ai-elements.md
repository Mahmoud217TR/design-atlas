---
id: "ai-elements"
title: "AI Elements (shadcn/ui)"
kind: "reference"
summary: "Copy-in React chat/agent components shaped to the AI SDK message-parts format; successor to Vercel's deprecated AI Elements."
tags: ["resources", "components", "react", "ai", "chat", "shadcn"]
aliases: ["ui.shadcn.com/docs/ai-elements", "vercel/ai-elements"]
status: "researched"
source_ids: ["S161"]
updated: "2026-12-25"
---

# AI Elements (shadcn/ui)

## Purpose and verified scope

Caption-named in [S161](../sources/S161.md) as "official React components for the Vercel AI SDK"; primary sources checked 2026-12-25 show that framing is stale: Vercel's ai-elements repo was deprecated end of Nov 2026 and replaced by shadcn/ui AI Elements (21 patterns). Copy-in registry, React+Next+Tailwind+shadcn, MIT, no package. The successor has no state/voice/canvas layer.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** The reference vocabulary for AI chat UI in React with zero runtime lock-in beyond the AI SDK parts format; the maintained successor is the starting point, not the deprecated Vercel repo.
- **Benefit:** Reach only for React+AI SDK work; for Vue it is a pattern reference to port. Free/MIT, tokens remap to dark+gold.
- **Costs/risks:** Parts-protocol lock-in to the AI SDK shape. No RTL/Arabic documentation — headless/copy-in means applying logical properties yourself. Starting on the deprecated Vercel repo is the trap the caption sets.
- **Verdict:** reach for it via the shadcn/ui successor (React+AI SDK); know it exists as Vue pattern reference. Do not start on the Vercel repo.
- **Evidence:** https://ui.shadcn.com/docs/ai-elements · https://github.com/vercel/ai-elements

## Related

[assistant-ui](assistant-ui.md), [prompt-kit](prompt-kit.md), [HextaUI](hextaui.md).

## Evidence

[S161](../sources/S161.md). No installation or runtime test was performed.
