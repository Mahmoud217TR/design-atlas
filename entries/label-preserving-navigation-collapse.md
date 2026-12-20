---
id: "label-preserving-navigation-collapse"
title: "Label-preserving navigation collapse"
kind: "pattern"
summary: "Keep destination names when compacting a navigation bar."
tags: ["navigation", "tabs", "scroll", "animation", "content"]
aliases: ["shrinking tab bar", "text-first navigation"]
status: "mapped"
source_ids: ["S077"]
updated: "2026-12-20"
---

# Label-preserving navigation collapse

## Scope

The caption proposes dropping icons before labels as a tab bar shrinks on scroll; a sampled transit-app frame retains the destination words. Its three-second heuristic is an attributed claim, not a validated universal test.

## Apply or research next

Verify that the compact labels still fit, remain reachable and preserve selected state. Use stable accessible names and test translated labels; do not make a scroll animation a prerequisite for navigation.

## Evidence

[S077](../sources/S077.md). Read those records for inspection scope.

## Related

[Expandable labeled rail](expanding-rail.md), [Persistent icon rail](icon-rail.md), [Gliding active indicator](active-indicator-glide.md).
