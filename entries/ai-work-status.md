---
id: "ai-work-status"
title: "AI work status"
kind: "pattern"
summary: "Indicate active generation while leaving progress claims grounded in real state."
tags: ["ai", "loading", "feedback", "animation"]
aliases: ["thinking shimmer", "image generating"]
status: "mapped"
source_ids: ["S088", "S201"]
updated: "2027-01-01"
---

# AI work status

## Source observation

The overview depicts a waiting shimmer and a separate image-generation placeholder.

## Adaptation and constraints

Use the appropriate text or image placeholder for actual pending work. Distinguish waiting, processing, error and completion; never invent percentages or assert hidden reasoning. Offer a useful static status when motion is reduced.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S088](../sources/S088.md). Read the source records for inspection scope and unfinished extraction.

## Related

[Submission pending state](submission-pending-state.md), [Geometry matched skeleton](geometry-matched-skeleton.md).

## AI waiting checklist (S201)

Caption-mapped from @uirazzak ([S201](../sources/S201.md)): a spinner says "wait", good AI design says why — Thinking: show elapsed time; Web search: count sources; Tool use: name the app; Task plan: show current step; Listening: move with the voice; Image making: let the picture come into focus; Code writing: show lines added; Stop button: always give a way out. All values must be real state, never invented progress or fake reasoning; pair with [Loader patterns](loader-patterns.md) and a reduced-motion static status. Arabic status text stays whole-phrase.
