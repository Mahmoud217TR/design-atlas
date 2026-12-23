---
id: "optimistic-ui"
title: "Optimistic interface update"
kind: "pattern"
summary: "Reflect a reversible change immediately while server confirmation is pending."
tags: ["loading", "feedback", "ux", "commerce"]
aliases: []
status: "mapped"
source_ids: ["S121"]
updated: "2026-12-23"
---

# Optimistic interface update

## What it does

Show a provisional cart or similar update instead of blocking on the network.

## Constraints and suggested application

Reconcile against server truth; rollback or explain failures. Do not mark payment complete before confirmation. Account for stock and concurrent changes.

## Evidence

[S121](../sources/S121.md). No runtime implementation was tested.
