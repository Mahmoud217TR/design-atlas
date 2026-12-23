---
id: "hold-to-confirm"
title: "Hold to confirm"
kind: "pattern"
summary: "Require a sustained press with reversible progress."
tags: ["animation", "microinteraction", "confirmation", "destructive-actions"]
aliases: []
status: "mapped"
source_ids: ["S001", "S093", "S122"]
updated: "2026-12-23"
---

# Hold to confirm

## What it does

Progress accumulates during a press and reverses if released before completion. Activate only once the threshold is met.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Constraints

Provide a keyboard-operable alternative and clear cancellation. A hold gesture does not replace server-side authorization or an undo policy.

## Evidence and next research

[S001](../sources/S001.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The inbox overview applies a sustained press to draft deletion. Keep progress cancelable before completion and provide an equivalent accessible confirmation route.

Evidence: [S093](../sources/S093.md). These observations do not verify code, timing or production behavior.

## December 23 source

The [primary confirmation study](https://www.dqnamo.com/lab/hold-to-confirm) describes adding a timed undo following the completed hold. The sustained gesture and undo remain distinct safeguards.

Evidence: [S122](../sources/S122.md).
