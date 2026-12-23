---
id: "undo-window"
title: "Recoverable action with undo"
kind: "pattern"
summary: "Complete a reversible action while offering a clear recovery route."
tags: ["recovery", "feedback", "destructive-actions"]
aliases: ["undo countdown", "undo instead of confirm"]
status: "mapped"
source_ids: ["S085", "S090", "S093", "S122"]
updated: "2026-12-23"
---

# Recoverable action with undo

## Source observation

The general overview shows a countdown undo notice; the usability caption recommends undo for reversible work; the inbox study labels archive with undo.

## Adaptation and constraints

Keep the original data recoverable for the actual window and make undo easy to reach. Use confirmation when reversal is unavailable or consequences justify it. Do not silently erase the recovery option while someone is using it.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S085](../sources/S085.md), [S090](../sources/S090.md), [S093](../sources/S093.md). Read the source records for inspection scope and unfinished extraction.

## Related

[Readable toast lifetime](readable-toast-lifetime.md), [Separate destructive actions](separate-destructive-actions.md).

## December 23 source

The dqnamo hold-confirmation example links deliberate deletion to a time-limited recovery period. Preserve an accessible alternative for both actions.

Evidence: [S122](../sources/S122.md).
