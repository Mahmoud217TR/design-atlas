---
id: "tilt-card-pointer"
title: "Pointer tilt card"
kind: "pattern"
summary: "A card leans in 3D toward the pointer with layered parallax."
tags: ["animation", "pointer", "cards", "hover"]
aliases: ["tilt card", "3d tilt", "pointer tilt"]
status: "mapped"
source_ids: ["S169"]
updated: "2027-01-01"
---

# Pointer tilt card

## What it does

Caption-named: the card leans towards the mouse. The pattern behind libraries such as Atropos JS.

## Apply it

Benefit: tactile depth for a featured card/product without WebGL. RotateX/rotateY from pointer position within the card, children translated on Z layers, glare optional; reset smoothly on leave. Small angles (≤8°) read premium; more reads toy-like.

## Constraints

Hover-only enhancement: touch and keyboard get the flat card with identical content/actions. Reduced motion: no tilt. RTL: lean direction follows pointer geometry, no mirroring needed; keep text layers unmirrored. Avoid tilt on dense data cards where reading stability matters.

## Related

[Atropos JS](atropos-js.md), [Velocity-based drag tilt](velocity-tilt.md).

## Evidence

[S169](../sources/S169.md). Caption/frame-mapped name and behaviour; no implementation tested.
