---
id: "design-md-loop"
title: "DESIGN.md loop"
kind: "checklist"
summary: "Extract \u2192 Spec \u2192 Build \u2192 Fix workflow for agent-built UI."
tags: ["ai", "workflow", "design-systems", "quality"]
aliases: ["extract spec build fix"]
status: "mapped"
source_ids: ["S196"]
updated: "2027-01-01"
---

# DESIGN.md loop

## The loop (S196)

Carousel-mapped from @thebotfather.ai ([S196](../sources/S196.md), 13 slides, 10 tools): describing a look in English makes agents guess spacing/fonts, so (1) Extract tokens from a reference or pull a real DESIGN.md ([Dembrandt](dembrandt.md), getdesign.md (see [awesome-design-md](awesome-design-md.md))), (2) Spec/lock rules before scaffolding ([Interfaces Skills](interfaces-skills.md), [oil-ui](oil-ui.md)), (3) Build, (4) Fix by clicking broken elements on localhost instead of describing bugs ([Agentation](agentation.md), React-only). Full link list comment-gated ("DESIGN"/"SKILLS"), not requested.

## Benefit and use

The workflow is the concept; the tools are interchangeable parts. It matches Marlo's MD-rules habit: tokens and rules live in files an agent can re-read, not in prompt poetry. Guardrails carry over: extracted brand tokens are reference only ([Refero Styles](refero-styles.md) rules), one audit layer at a time ([Impeccable](impeccable.md)/[Unslop](unslop.md) overlap), Arabic/RTL rules must be written into the spec explicitly — none of the named tools supplies them verified.
