---
id: "tool-call-chip"
title: "Tool execution chip"
kind: "pattern"
summary: "Represent a tool invocation as a compact inspectable event."
tags: ["ai", "workflow", "status", "feedback"]
aliases: []
status: "mapped"
source_ids: ["S088"]
updated: "2026-12-20"
---

# Tool execution chip

## Source observation

The overview shows a small tool-call status chip.

## Adaptation and constraints

Connect pending, complete and failed labels to actual execution. Offer relevant details without implying completion before a result returns; distinguish a request for approval from execution.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S088](../sources/S088.md). Read the source records for inspection scope and unfinished extraction.
