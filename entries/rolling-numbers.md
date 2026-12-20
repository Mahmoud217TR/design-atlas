---
id: "rolling-numbers"
title: "Rolling number display"
kind: "pattern"
summary: "Roll digit columns to a new numeric value."
tags: ["animation", "microinteraction", "css", "numbers"]
aliases: ["odometer", "rolling counter", "animated digits"]
status: "mapped"
source_ids: ["S003", "S026"]
updated: "2026-12-20"
---

# Rolling number display

## What it does

Clip vertical stacks of digits and translate them to the new places. Preserve readable underlying values for assistive technology. A second caption describes a CSS-variable version: round()/mod() select place values, clamp() hides unused places, and translate transitions the columns. JavaScript may still supply values; it need not drive the animation.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Constraints

Check support and exact arithmetic for negatives, decimals, localization and digit rollover before implementation. The reel is not a tested drop-in solution.

## Evidence and next research

[S003](../sources/S003.md), [S026](../sources/S026.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Ease motion deliberately](easing.md), [Frequency-sensitive animation](frequency-sensitive-motion.md).
