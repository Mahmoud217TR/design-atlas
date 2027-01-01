---
id: "bencho"
title: "Bencho"
kind: "reference"
summary: "Interactive React component reference with agent-oriented discovery."
tags: ["resources", "components", "react", "microinteraction", "ai"]
aliases: ["bencho.dev"]
status: "researched"
source_ids: ["S105", "S129", "S160", "S180", "S209"]
updated: "2027-01-01"
---

# Bencho

## Scope and evidence

The social slide names interactive React components and microinteractions. The primary homepage confirms a React component collection and categorizes examples by interaction such as pressing, hovering, dragging and typing.

## Evaluate later

Use as a discovery source when selecting an interaction, then inspect the chosen example, dependency list and license. A large gallery does not mean every example fits the current product.

Identity and the narrow primary-page descriptions above were checked on 2026-12-21. No complete animation review, source-code audit, license verification, installation or compatibility test was performed. The evaluation prompts are suggested next steps.

## References

- [Project page](https://bencho.dev/). Read as primary page text; live component behavior was not exercised.
- [S105](../sources/S105.md), [carousel slide 2](https://www.instagram.com/p/DgmsSK_CNEh/?img_index=2). The social creator is a curator, not established as the author of the resource.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Taste, not coverage. Versus shadcn/Magic UI/Motion Primitives, the differentiator is finished, gesture-first moments (slide-to-confirm, liquid toggle, magnifying dock) and the sound set, which almost no component library ships. Not a form/dashboard system and does not try to be.
- **Benefit:** One distinctive moment on a React marketing page or portfolio piece — the anti-template itch — and the MIT free set costs nothing. The sounds are framework-free, so that part ports to Vue/Laravel; blocks do not. Dark mode follows `.dark`/`data-theme`, so dark+gold is a token remap. No RTL/Arabic support found in primary docs — unverified; assume gesture/drag blocks need manual RTL testing.
- **Costs/risks:** Young (repo created Oct 2026, ~265 stars, single maintainer), counts drift between pages, pricing internally inconsistent (€99/yr on pricing page vs €79/yr or €129 once on terms/licence pages — verify at checkout). Pro licence bars redistributing blocks as a kit. Accessibility/reduced-motion handling not documented in sources checked — unverified.
- **Verdict:** know it exists — React showcase moments and UI sounds (any stack); not a foundation for Vue/Laravel platforms.
- **Evidence:** https://bencho.dev/ · https://github.com/cabralorenzo/bencho · https://bencho.dev/pricing · https://bencho.dev/licence

## Related concepts

[Voice capture control](voice-capture-control.md), [Active indicator glide](active-indicator-glide.md), [Hold to confirm](hold-to-confirm.md).

## December 24 source variation

Caption calls out tuning example blocks with controls before copying. Existing primary checked interaction examples remain the reference. Verify selected example and license rather than extrapolating promotional free counts.

Evidence: [S129](../sources/S129.md). No new runtime verification is claimed.

## December 25 provenance (S160)

Caption lists this among seven "UI motion libraries" (OrbUI, beUI, Bencho, Transitions.dev, HorizonX, Motion Brew, Tactile UI). Gesture-first showcase moments plus UI sounds; contrast [Motion Brew](motion-brew.md) finished product cards and [OrbUI](orbui.md) agent-state pieces. Provenance only; links were comment-gated ("MOTION") and not requested.

Evidence: [S160](../sources/S160.md).

## S180 provenance

Named among 18 anti-slop libraries in [S180](../sources/S180.md); duplicate listing, provenance only. Caption "most open source" is a creator claim; links comment-gated ("LINKS"), not requested.

## January 1 source variation

[S209](../sources/S209.md) (@dailywebdesign by @suraj.dsgn, "Best UI Resources for Modern Interfaces") lists this (interface inspiration) — provenance only, verdict unchanged. MVP guide comment-gated ("PROMPTS"), not requested.
