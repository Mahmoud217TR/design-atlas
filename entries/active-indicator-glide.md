---
id: "active-indicator-glide"
title: "Active navigation indicator"
kind: "pattern"
summary: "Keep current location clear with a selected-item treatment and optional motion."
tags: ["animation", "microinteraction", "navigation", "tabs", "sidebar", "visual-style"]
aliases: ["gliding active indicator", "liquid tabs", "sliding pill", "floating notch", "edge bar"]
status: "mapped"
source_ids: ["S001", "S002", "S085", "S089", "S092", "S095", "S099", "S108", "S168", "S172"]
updated: "2027-01-01"
---

# Active navigation indicator

## What it does

Make current location clear in tabs or a sidebar. In the gliding-pill variant, lead with the forward edge and let the trailing edge settle; other selection treatments can remain still.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S001](../sources/S001.md), [S002](../sources/S002.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The general overview adds a liquid-styled tab indicator. Felt examples name a moving pill, bulged surface, raised notch, filled icon, expanded label and floating bubbles; glass examples add glow, raised selection and a detached side control. A sampled Ariakit edge-bar frame uses a slim marker beside the selected row. These are presentation variants of location/selection feedback. Keep selected state distinguishable from temporary hover or focus; not every variant must glide or use the same deformation.

Evidence: [S085](../sources/S085.md), [S089](../sources/S089.md), [S092](../sources/S092.md), [S095](../sources/S095.md), [S099](../sources/S099.md). These observations do not verify code, timing or production behavior.


## Further source context

Pagination pills, tracks and selected segments are further current-location treatments. Selection remains understandable without decorative movement.

Evidence: [S108](../sources/S108.md). Caption or sampled-frame evidence does not establish a working implementation.

## Tab glide / gliding tab (S168, S172)

Two creators name the same behaviour in plain words: "tab glide" (@buildwithkiran.ai, [S168](../sources/S168.md)) and "gliding tab" (@aimn.dev, [S172](../sources/S172.md)) — the highlight slides to the picked tab. Provenance for this entry; the ask-by-name phrasing is the useful addition for prompting agents. RTL: indicator travels along inline axis; measure real tab rects rather than assuming order.
