---
id: "toggle-squash"
title: "Squashing toggle"
kind: "pattern"
summary: "Stretch a moving switch thumb, then restore its shape."
tags: ["animation", "microinteraction"]
aliases: []
status: "mapped"
source_ids: ["S001", "S165", "S172"]
updated: "2027-01-01"
---

# Squashing toggle

## What it does

Animate thumb position and scale together; return to its resting circle after travel.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S001](../sources/S001.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Squash and stretch](squash-stretch.md), [Unambiguous toggle state](clear-toggle-state.md).

## Further source context

[S165](../sources/S165.md) frame-shows the same squash-and-stretch on a toggle knob flipping on, as one of ten high-craft transitions. Provenance/variant only; no new mechanics verified.

## Toggle squash (S172)

@aimn.dev lists "toggle squash" among named animations ([S172](../sources/S172.md)); same behaviour as this entry (and S165 squash-and-stretch). Provenance only.
