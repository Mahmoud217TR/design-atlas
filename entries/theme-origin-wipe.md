---
id: "theme-origin-wipe"
title: "Theme wipe from the toggle"
kind: "pattern"
summary: "Spread a theme change outward from its switch."
tags: ["animation", "microinteraction", "theme"]
aliases: []
status: "mapped"
source_ids: ["S003"]
updated: "2026-12-20"
---

# Theme wipe from the toggle

## What it does

Reveal the new theme using a mask centered on the activating control, while keeping the underlying preference update reliable.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S003](../sources/S003.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Resolve theme before first paint](initial-theme-resolution.md).
