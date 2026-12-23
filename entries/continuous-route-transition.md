---
id: "continuous-route-transition"
title: "Continuous route transition"
kind: "pattern"
summary: "Keep a coherent visible surface during navigation rather than flashing an empty frame."
tags: ["navigation", "loading", "animation"]
aliases: []
status: "mapped"
source_ids: ["S121"]
updated: "2026-12-23"
---

# Continuous route transition

## What it does

Retain the outgoing page or common shell until incoming content is ready, then make the swap clear.

## Constraints and suggested application

Preserve focus and route semantics; ensure reduced-motion users get an immediate non-flashing transition.

## Evidence

[S121](../sources/S121.md). No runtime implementation was tested.
