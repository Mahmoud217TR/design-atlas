---
id: "push-drawer"
title: "Push navigation drawer"
kind: "pattern"
summary: "Shift the page to make room for navigation."
tags: ["navigation", "sidebar"]
aliases: []
status: "mapped"
source_ids: ["S008", "S096", "S100", "S109", "S164"]
updated: "2026-12-25"
---

# Push navigation drawer

## What it does

Move the content region aside while opening the navigation area.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Evidence and next research

[S008](../sources/S008.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The menu poster describes the foreground page shrinking slightly and moving right to reveal navigation behind it. This is a push-back visual variant; ordinary push navigation does not require scaling. The later sidebar list repeats the push family.

Evidence: [S096](../sources/S096.md), [S100](../sources/S100.md). These observations do not verify code, timing or production behavior.


## Further source context

The full-screen menu caption repeats this family. Its suggested use cases are design prompts, not universal suitability rules. Define dismissal, focus return and a reduced-motion state.

Evidence: [S109](../sources/S109.md). Caption or sampled-frame evidence does not establish a working implementation.

## Right-side push variant (S164)

Caption item 4: menu enters from the right and pushes the website over, so it looks like it was underneath the whole time — a push/reveal hybrid presentation of this pattern. Caption-level only. RTL: "from the right" is the LTR reading-end side; in Arabic the equivalent is entry from the inline-end (left) unless deliberately chosen otherwise — mirror, don't copy the side.

Evidence: [S164](../sources/S164.md).
