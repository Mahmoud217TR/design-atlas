---
id: "initial-theme-resolution"
title: "Resolve theme before first paint"
kind: "pattern"
summary: "Avoid briefly rendering the wrong theme."
tags: ["frontend", "quality", "theme"]
aliases: []
status: "mapped"
source_ids: ["S022"]
updated: "2026-12-20"
---

# Resolve theme before first paint

## What it does

Resolve the persisted or system theme before the initial styled frame, with an implementation compatible with the project's rendering and CSP rules.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Evidence and next research

[S022](../sources/S022.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.
