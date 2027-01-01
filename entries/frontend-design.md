---
id: "frontend-design"
title: "Frontend Design plugin"
kind: "reference"
summary: "Anthropic's official Claude skill for committing to an aesthetic direction before building UI."
tags: ["resources", "ai", "design-tools", "workflow"]
aliases: ["frontend-design", "claude-plugins-official"]
status: "researched"
source_ids: ["S149", "S186"]
updated: "2027-01-01"
---

# Frontend Design plugin

## Purpose and verified scope

Named in [S149](../sources/S149.md); install command verified against Anthropic's official plugin marketplace. Checked 2026-12-25: one skill guiding the agent to choose typography, palette, motion and detail up front and avoid generic AI aesthetics. Plain Agent Skills format, stack-agnostic, no runtime dependency. Free; Apache 2.0 per secondary check of the skill folder — the plugin README itself does not state a license, so verify before redistributing.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Preventive, generative direction-setting. Against [Unslop](unslop.md)'s corrective post-build audit and [Impeccable](impeccable.md)'s detector, it is the opposite end of the workflow: direction first, audit last. Official provenance means it tracks Claude's own failure modes.
- **Benefit:** Directly serves an anti-template standard for QIT and portfolio work at zero marginal cost inside Claude Code; Vue and Blade output benefit equally.
- **Costs/risks:** Guidance, not enforcement — output still needs review, and a strong aesthetic push can fight an existing brand system unless constrained. No Arabic typography or RTL guidance verified; supply those requirements explicitly. The skill is free, the agent plan is not.
- **Verdict:** reach for it — default direction-setting skill before agent-built UI, paired with Unslop or Impeccable after.
- **Evidence:** https://github.com/anthropics/claude-plugins-official/blob/main/plugins/frontend-design/README.md

## Evidence

[S149](../sources/S149.md). No installation or runtime test was performed.

## S186 provenance

Named in the seven-skill unslop stack in [S186](../sources/S186.md); caption counts are creator claims, not re-verified here; duplicate listing, provenance only. Full guide comment-gated ("UNSLOP"), not requested.
