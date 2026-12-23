---
id: "anticipatory-pagination"
title: "Anticipatory pagination"
kind: "pattern"
summary: "Fetch the next page before the user reaches the visible end of results."
tags: ["pagination", "loading", "performance", "search"]
aliases: []
status: "mapped"
source_ids: ["S121"]
updated: "2026-12-23"
---

# Anticipatory pagination

## What it does

Prepare the next result batch as the current list approaches its boundary.

## Constraints and suggested application

Avoid unbounded memory or traffic; preserve scroll restoration, accessible pagination and a manual continuation option.

## Evidence

[S121](../sources/S121.md). No runtime implementation was tested.
