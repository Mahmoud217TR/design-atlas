---
id: "intent-based-prefetch"
title: "Intent-based prefetch"
kind: "pattern"
summary: "Prepare likely destinations before the navigation request."
tags: ["loading", "performance", "navigation", "ux"]
aliases: []
status: "mapped"
source_ids: ["S121"]
updated: "2026-12-23"
---

# Intent-based prefetch

## What it does

Use a credible pointer or focus signal to start a low-priority fetch for a likely next page.

## Constraints and suggested application

Respect bandwidth, touch devices and caching. Never prefetch state-changing requests or sensitive data indiscriminately.

## Evidence

[S121](../sources/S121.md). No runtime implementation was tested.
