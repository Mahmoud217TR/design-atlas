---
id: "chat-sdk"
title: "Chat SDK (Vercel)"
kind: "reference"
summary: "One TypeScript bot deployed to Slack, Teams, Discord, Telegram, WhatsApp and more, with native JSX cards."
tags: ["resources", "ai", "chat", "workflow"]
aliases: ["chat-sdk.dev", "vercel/chat"]
status: "researched"
source_ids: ["S161"]
updated: "2026-12-25"
---

# Chat SDK (Vercel)

## Purpose and verified scope

Caption-named in [S161](../sources/S161.md) among chat UI kits; primary sources checked 2026-12-25 show it is not a UI kit but a bot-platform SDK: one TypeScript bot across Slack/Teams/Google Chat/Discord/Telegram/GitHub/Linear/WhatsApp, JSX cards rendered natively per platform, AI streaming, Redis/memory state. MIT, public beta since Feb 2026, ~2.5k stars, very active.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Multi-platform agent channels from one codebase — nothing else in the atlas covers Slack/Telegram/WhatsApp bots as one surface. Relevant to Marlo's bot experiments as a TypeScript service beside Laravel.
- **Benefit:** Free/MIT; Arabic rendering is platform-native, so RTL is largely the platform's problem.
- **Costs/risks:** Beta APIs and adapter variance (e.g. WhatsApp 24-hour window rules). It does not build in-app chat UI — do not reach for it for that.
- **Verdict:** know it exists — reach for multi-platform bots; agent channels, not chat UI.
- **Evidence:** https://chat-sdk.dev · https://github.com/vercel/chat

## Related

[CopilotKit](copilotkit.md), [assistant-ui](assistant-ui.md).

## Evidence

[S161](../sources/S161.md). No installation or runtime test was performed.
