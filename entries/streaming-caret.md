---
id: "streaming-caret"
title: "Streaming response caret"
kind: "pattern"
summary: "Mark where an incrementally arriving response currently ends."
tags: ["ai", "chat", "streaming", "feedback"]
aliases: []
status: "mapped"
source_ids: ["S088"]
updated: "2026-12-20"
---

# Streaming response caret

## Source observation

The overview names a streaming caret beside text.

## Adaptation and constraints

Tie the caret to streaming state and remove it when finished or interrupted. Preserve text selection and avoid repeatedly announcing the entire response as new text arrives.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S088](../sources/S088.md). Read the source records for inspection scope and unfinished extraction.
