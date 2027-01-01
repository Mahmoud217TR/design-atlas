---
id: "liquid-like-fill"
title: "Liquid like feedback"
kind: "pattern"
summary: "Fill a favorite icon with a settling liquid effect."
tags: ["animation", "microinteraction"]
aliases: []
status: "mapped"
source_ids: ["S001", "S172"]
updated: "2027-01-01"
---

# Liquid like feedback

## What it does

Animate the fill level and brief surface motion while keeping the final selected state unambiguous.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S001](../sources/S001.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Liquid heart (S172)

@aimn.dev's "liquid heart" ([S172](../sources/S172.md)): a heart fills with liquid on like — the same fill behaviour as this entry applied to a heart glyph. Variant/provenance; keep the unfilled state legible and announce pressed state, not just fill level.
