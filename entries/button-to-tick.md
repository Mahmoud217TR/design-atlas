---
id: "button-to-tick"
title: "Button-to-tick success morph"
kind: "pattern"
summary: "A submit button shrinks, spins and becomes a tick to confirm completion."
tags: ["animation", "microinteraction", "buttons", "forms", "feedback"]
aliases: ["button to tick", "success morph", "submit tick"]
status: "mapped"
source_ids: ["S168"]
updated: "2027-01-01"
---

# Button-to-tick success morph

## What it does

Caption-named: the button shrinks, spins, and becomes a tick after submission.

## Apply it

Benefit: confirmation in place, where the user's attention already is — no toast hunt. Sequence: pending state (disabled, spinner or progress) → collapse width → draw the tick stroke → hold → restore or navigate. Pair with a text/aria-live confirmation ('Saved') because a tick alone is ambiguous and invisible to screen readers. Laravel/Vue forms: drive from the actual response, never optimistically for irreversible actions.

## Constraints

Reduced motion: swap label to a success state without spin. Keep the button's accessible name updated through states; do not shrink the hit target while it is still the only way to retry. Tick draw is direction-neutral; label text morph must not letter-split Arabic.

## Related

[Submission pending state](submission-pending-state.md), [Response feedback](response-feedback.md), [Label text morph](label-text-morph.md).

## Evidence

[S168](../sources/S168.md). Caption/frame-mapped name and behaviour; no implementation tested.
