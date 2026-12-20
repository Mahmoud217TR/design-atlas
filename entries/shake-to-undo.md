---
id: "shake-to-undo"
title: "Shake-triggered undo"
kind: "pattern"
summary: "Offer an undo action through a device-shake gesture."
tags: ["mobile", "gestures", "recovery"]
aliases: []
status: "mapped"
source_ids: ["S084"]
updated: "2026-12-20"
---

# Shake-triggered undo

## Source observation

Shake to undo is named in the iOS overview.

## Adaptation and constraints

Always provide an ordinary visible undo route. Define which last action is recoverable and how accidental shakes are handled; the gesture is an optional shortcut.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S084](../sources/S084.md). Read the source records for inspection scope and unfinished extraction.

## Related

[Undo window](undo-window.md).
