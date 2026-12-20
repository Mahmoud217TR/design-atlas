---
id: "stop-regenerate"
title: "Stop and regenerate controls"
kind: "pattern"
summary: "Let users interrupt generation and deliberately request an alternative."
tags: ["ai", "chat", "control", "recovery"]
aliases: []
status: "mapped"
source_ids: ["S088"]
updated: "2026-12-20"
---

# Stop and regenerate controls

## Source observation

The overview places stop and regeneration behavior in one example.

## Adaptation and constraints

Expose cancellation while work is running and define whether partial output remains. Regeneration should preserve useful context and explain which output is being replaced.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S088](../sources/S088.md). Read the source records for inspection scope and unfinished extraction.
