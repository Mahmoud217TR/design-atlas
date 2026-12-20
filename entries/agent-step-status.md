---
id: "agent-step-status"
title: "Agent step status"
kind: "pattern"
summary: "Expose a compact sequence of actual workflow steps."
tags: ["ai", "status", "feedback", "workflow"]
aliases: ["agent step ticker"]
status: "mapped"
source_ids: ["S088"]
updated: "2026-12-20"
---

# Agent step status

## Source observation

A step-ticker thumbnail presents several checked tasks.

## Adaptation and constraints

Drive the list from real tool/workflow events. Distinguish planned, running, completed and failed work, and keep a readable history if a rotating label hides previous steps.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S088](../sources/S088.md). Read the source records for inspection scope and unfinished extraction.
