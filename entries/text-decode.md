---
id: "text-decode"
title: "Scramble-to-text reveal"
kind: "pattern"
summary: "Resolve temporary character noise into readable text."
tags: ["animation", "microinteraction"]
aliases: []
status: "mapped"
source_ids: ["S003", "S103"]
updated: "2026-12-20"
---

# Scramble-to-text reveal

## What it does

Animate a decorative text layer and settle on the actual headline; keep a stable accessible text equivalent.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S003](../sources/S003.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Further source context

The caption repeats noise-to-text resolution and adds a marker-accompanied variant. Keep both in the same resolution family; the marker’s exact movement was not inspected.

Evidence: [S103](../sources/S103.md). This does not verify a working implementation.
