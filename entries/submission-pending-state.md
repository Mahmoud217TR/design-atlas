---
id: "submission-pending-state"
title: "Submission pending state"
kind: "pattern"
summary: "Make an in-flight action visibly non-repeatable."
tags: ["frontend", "quality", "forms", "buttons"]
aliases: []
status: "mapped"
source_ids: ["S022", "S119"]
updated: "2026-12-22"
---

# Submission pending state

## What it does

Change the label or feedback while a request is pending and prevent unintended repeated activation.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Constraints

A disabled button is only a UI guard. Important operations still need server-side duplicate protection or idempotency.

## Evidence and next research

[S022](../sources/S022.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## December 22 intake

The caption additionally calls for keeping the button width stable while showing the saving state. Reserve enough space for its label/spinner and prevent repeated activation while the request is pending. Re-enable recovery after a failure; the existing server-side duplicate-protection constraint still applies.

Evidence: [S119](../sources/S119.md).
