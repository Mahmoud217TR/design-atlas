---
id: "staggered-reveal"
title: "Staggered reveal"
kind: "pattern"
summary: "Offset related item entrances to establish a readable sequence."
tags: ["animation", "lists", "hierarchy", "scroll", "typography"]
aliases: ["line-by-line reveal"]
status: "mapped"
source_ids: ["S094", "S096", "S103", "S107", "S111", "S165"]
updated: "2026-12-29"
---

# Staggered reveal

## Source observation

The motion overview names staggering; the command-palette poster describes results arriving in a stagger.

## Adaptation and constraints

Keep the full list usable without waiting through a long cascade. Define interruption and a reduced-motion version with the same reading order.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S094](../sources/S094.md), [S096](../sources/S096.md). Read the source records for inspection scope and unfinished extraction.


## Further source context

The typography caption applies sequential timing to words. Preserve the semantic reading order and do not make a whole paragraph wait through a decorative word-by-word cascade.

Evidence: [S103](../sources/S103.md). This does not verify a working implementation.


## Scroll-effect reference variation

The scroll collection adds a line-by-line text example. This is a sequencing variant: the label does not establish whether scrolling directly scrubs line progress or simply triggers an entrance. Preserve the final readable text and determine the trigger before implementing.

Evidence: [S107](../sources/S107.md), caption and sampled frames. No specific library, timing curve or working implementation was verified.


## Further source context

The motion-vocabulary caption repeats this concept. Its example delays and durations are suggested starting values, not verified universal thresholds. Exact carousel prompts and all motion states were not inspected.

Evidence: [S111](../sources/S111.md). Caption or sampled-frame evidence does not establish a working implementation.

## Further source context

[S165](../sources/S165.md) names stagger among ten high-craft transitions; its demo (red "+" apparently expanding menu items) was not verified frame-by-frame, so this is provenance only.
