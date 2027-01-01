---
id: "rolling-numbers"
title: "Rolling number display"
kind: "pattern"
summary: "Roll digit columns to a new numeric value."
tags: ["animation", "microinteraction", "css", "numbers"]
aliases: ["odometer", "rolling counter", "animated digits"]
status: "mapped"
source_ids: ["S003", "S026", "S103", "S111", "S165", "S190"]
updated: "2027-01-01"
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


## Further source context

The caption includes a numeric count-up reference. This establishes another animated-number use case, not evidence that the video uses digit columns. Choose value interpolation or rolling presentation deliberately; the existing column technique is not implied by the new source.

Evidence: [S103](../sources/S103.md). This does not verify a working implementation.


## Further source context

The motion-vocabulary caption repeats this concept. Its example delays and durations are suggested starting values, not verified universal thresholds. Exact carousel prompts and all motion states were not inspected.

Evidence: [S111](../sources/S111.md). Caption or sampled-frame evidence does not establish a working implementation.

## Further source context

[S165](../sources/S165.md) frame-shows an odometer-style number rolling as a slider changes — value tied to a continuous control, so digit columns must track interruption/reversal cleanly. Arabic-Indic digits (٠١٢٣) need their own column glyphs and tabular widths; do not assume Latin digit metrics.

## 36 number effects (S190)

Frame-mapped from @builtbyzeroth ([S190](../sources/S190.md)): 24 of 36 labels legible — Odometer, Flip Card, Slot Machine, Digit Roll, Push Up, Pop, Retype, Stagger, Countdown, Progress, Ring, Gauge, Delta Badge, Bar Labels, Sparkline, Big Count, Badge, Rating, Dice, Abacus, Calendar, Elevator, Dial, Ruler; "Count Up" position unverified, remaining labels illegible. The 8 promised libraries were not shown and are comment-gated ("NUMBER"), not requested.

Judgement: odometer/digit-roll/count-up suit KPI changes; slot-machine/dice suit playful contexts only and must never obscure the true value; gauge/ring/sparkline are data-viz, see [Apache ECharts](apache-echarts.md) before hand-rolling. Arabic-Indic digits need tabular figures and correct direction; keep the final value as accessible text.
