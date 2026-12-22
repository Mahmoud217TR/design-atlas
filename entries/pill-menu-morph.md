---
id: "pill-menu-morph"
title: "Pill-to-menu morph"
kind: "pattern"
summary: "Transform compact pill navigation into a menu."
tags: ["animation", "navigation", "menus"]
aliases: ["button to panel"]
status: "mapped"
source_ids: ["S018", "S096", "S109"]
updated: "2026-12-22"
---

# Pill-to-menu morph

## What it does

Keep the compact navigation recognizable while its enclosing shape expands into the menu surface.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S018](../sources/S018.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The menu poster applies the same enclosing-surface transformation to a small action button becoming an options panel. Preserve the trigger’s spatial identity while content enters, and keep collapsed items out of the focus order.

Evidence: [S096](../sources/S096.md). These observations do not verify code, timing or production behavior.


## Further source context

The full-screen menu caption repeats this family. Its suggested use cases are design prompts, not universal suitability rules. Define dismissal, focus return and a reduced-motion state.

Evidence: [S109](../sources/S109.md). Caption or sampled-frame evidence does not establish a working implementation.
