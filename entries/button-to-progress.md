---
id: "button-to-progress"
title: "Button to progress morph"
kind: "pattern"
summary: "The submit button morphs into a progress indicator while the action runs (name clipped in source)."
tags: ["animation", "microinteraction", "buttons", "forms", "loading"]
aliases: ["button to progress", "send morphs", "progress button"]
status: "partial"
source_ids: ["S172"]
updated: "2027-01-01"
---

# Button to progress morph

## What it does

Frame-mapped with clipped label 'Button to progre…' and a Send button morphing; exact creator name unverified, behaviour read as button collapsing into progress. Recorded as partial for that reason.

## Apply it

Benefit: pending state stays attached to the action, preventing duplicate submits. Collapse label to a spinner/progress bar inside the button footprint, disable re-entry, then resolve to success (see button-to-tick) or restore with error. Determinate progress only when real; otherwise indeterminate, never fake percentages.

## Constraints

Reduced motion: label swap to 'Sending…' with disabled state. aria-busy and live-region result; accessible name tracks state. Progress fill direction mirrors in RTL (inline-start origin).

## Related

[Button-to-tick success morph](button-to-tick.md), [Submission pending state](submission-pending-state.md).

## Evidence

[S172](../sources/S172.md). Caption/frame-mapped name and behaviour; no implementation tested.
