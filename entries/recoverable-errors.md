---
id: "recoverable-errors"
title: "Recoverable request errors"
kind: "pattern"
summary: "Explain failed work and offer a next step."
tags: ["frontend", "quality", "errors"]
aliases: []
status: "mapped"
source_ids: ["S022", "S121"]
updated: "2026-12-23"
---

# Recoverable request errors

## What it does

Exit the pending state, preserve useful input and show an actionable retry or correction path.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Evidence and next research

[S022](../sources/S022.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## December 23 source

Variant: bounded automatic reconnection with a visible retry timer. Offer manual retry and cancellation; only retry operations that are safe to repeat and avoid duplicate side effects.

Evidence: [S121](../sources/S121.md).
