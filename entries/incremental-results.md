---
id: "incremental-results"
title: "Incremental results"
kind: "pattern"
summary: "Display validated partial results as they become available."
tags: ["loading", "search", "streaming", "feedback"]
aliases: []
status: "mapped"
source_ids: ["S121"]
updated: "2026-12-23"
---

# Incremental results

## What it does

Render arriving records progressively rather than blocking on the entire batch.

## Constraints and suggested application

Keep reading order stable; indicate whether results are complete and handle partial failures.

## Evidence

[S121](../sources/S121.md). No runtime implementation was tested.
