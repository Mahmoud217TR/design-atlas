---
id: "password-reveal-continuity"
title: "Continuous password reveal"
kind: "pattern"
summary: "Maintain spatial continuity when revealing characters."
tags: ["forms", "password", "feedback", "animation"]
aliases: []
status: "mapped"
source_ids: ["S032"]
updated: "2026-12-20"
---

# Continuous password reveal

## What it does

The caption proposes monospaced dot-to-character continuity instead of an abrupt replacement. Preserve native password-field behavior and copying.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S032](../sources/S032.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.
