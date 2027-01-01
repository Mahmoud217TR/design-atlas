---
id: "kokonut-ui"
title: "KokonutUI"
kind: "reference"
summary: "Open-source copy-in React components centred on AI chat and agent interfaces."
tags: ["resources", "components", "react", "animation", "ai", "chat"]
aliases: ["kokonutui.com", "Coconut UI"]
status: "researched"
source_ids: ["S091", "S137", "S183", "S203"]
updated: "2027-01-01"
---

# KokonutUI

## Purpose and verified scope

First mapped from [S091](../sources/S091.md); shown again on screen in [S137](../sources/S137.md) spelled KokonutUI (K, not Coconut) with its domain, resolving that caption's ambiguous name. Primary site and repository checked 2026-12-25: a shadcn-registry set of copy-in React components (React/Next.js/TypeScript/Tailwind v4/Motion), 100+ free components by the conservative count.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** App-specific interaction patterns, especially AI-agent UI — chat, tool approval, diffs, citations, model selection, voice — where [React Bits](react-bits.md)/[Magic UI](magic-ui.md) offer decorative landing effects and [shadcn/ui](shadcn-ui.md) offers neutral primitives. Against [Watermelon UI](watermelon-ui.md) it is narrower and more distinctive.
- **Benefit:** Saves design time on a React AI/agent product surface; free set is MIT for personal and commercial use, actively maintained since 2024. Vue value is inspiration only — porting Motion-heavy React costs about as much as native design. Dark-mode attention appears in its changelog; still re-tokenise for dark-and-gold. No RTL claim found; manually test chat alignment, drawers and directional motion.
- **Costs/risks:** React/Next/Tailwind 4/Motion assumptions; a paid Pro tier ($159 one-time per person at check) is not justified for occasional cards/buttons; novelty risk; copied code is owned code.
- **Verdict:** know it exists — reach only for React AI/agent UI or one signature card/button; otherwise noise for the current stack.
- **Evidence:** https://kokonutui.com · https://github.com/kokonut-labs/kokonutui

## Evidence

[S091](../sources/S091.md), [S137](../sources/S137.md). No installation, runtime test or accessibility audit was performed.

## S183 provenance

Named among six motion UI libraries in [S183](../sources/S183.md) (caption counts, e.g. component totals, are creator claims, not re-verified); duplicate listing, provenance only. The 6th library is comment-gated ("UI") and unnamed.

## January 1 source variation

[S203](../sources/S203.md) (@saad.b.ai) lists this among 8 links to give Claude before building, with the advice to pick one hero moment and keep the rest calm — provenance only, verdict unchanged. Guide comment-gated ("MOTION"), not requested.
