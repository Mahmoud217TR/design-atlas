---
id: "content-first-loading"
title: "Content-first loading"
kind: "principle"
summary: "Let useful text arrive without waiting for decorative assets."
tags: ["loading", "performance", "content", "ux"]
aliases: []
status: "mapped"
source_ids: ["S090"]
updated: "2026-12-20"
---

# Content-first loading

## Source observation

The caption recommends text before assets; the opening comparison shows useful product content while visuals are pending.

## Adaptation and constraints

Keep readable content available as images load, reserve image geometry and avoid moving an action when an asset arrives. Select an actual loading strategy appropriate to the page.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S090](../sources/S090.md). Read the source records for inspection scope and unfinished extraction.

## Related

[Image space reservation](image-space-reservation.md), [Geometry matched skeleton](geometry-matched-skeleton.md).
