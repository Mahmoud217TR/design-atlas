---
id: "progress-ring-to-checkbox"
title: "Progress ring to checkbox morph"
kind: "pattern"
summary: "A progress ring completes, then morphs into a checkbox that draws its checkmark."
tags: ["animation", "microinteraction", "loading", "confirmation", "feedback"]
aliases: ["ring to checkbox"]
status: "mapped"
source_ids: ["S165"]
updated: "2026-12-29"
---

# Progress ring to checkbox morph

## What it does

Frame-observed: a circular progress ring fills, then reshapes into a checkbox outline which draws its checkmark — loading and completion are one continuous object.

## Benefit and use when

Use for task/upload/save flows with a checklist or settings semantics: the morph ties "working" to "done and recorded" in a single glyph, stronger than a spinner replaced by a tick. Distinct from [Drawn success confirmation](checkmark-confirmation.md), where the ring is drawn as decoration after success rather than carrying real progress first.

## Implementation sketch

One SVG: circle with stroke-dasharray for progress; on completion, animate the circle path into a rounded rect (path interpolation or crossfade between shapes at matched stroke), then draw the check via stroke-dashoffset. Vue/React drive progress from real state; indeterminate progress should not fake a fill percentage.

## Constraints

RTL: ring fill direction and check draw direction can mirror; checkbox placement follows inline-start conventions. Reduced motion: static ring percentage or instant checkbox. Expose progress (`role=progressbar` / aria-valuenow) and completion text to assistive tech; never morph to checked before the underlying operation confirms.

## Evidence

[S165](../sources/S165.md), frame-mapped from sampled frames (muted, audio not transcribed). No runtime implementation was tested.
