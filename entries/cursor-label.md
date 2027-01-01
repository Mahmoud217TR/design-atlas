---
id: "cursor-label"
title: "Cursor label"
kind: "pattern"
summary: "The pointer becomes a word such as 'View' over interactive media."
tags: ["animation", "pointer", "hover", "gallery"]
aliases: ["cursor label", "view cursor", "custom cursor label"]
status: "mapped"
source_ids: ["S169"]
updated: "2027-01-01"
---

# Cursor label

## What it does

Caption-named: the mouse turns into the word 'view'.

## Apply it

Benefit: explicit affordance over large clickable media where a button would clutter. A pill follows the pointer (lerped) inside the target area, native cursor hidden only there; label names the action (View, Play, Drag). The underlying element stays a real link/button with its own accessible name.

## Constraints

Touch/keyboard: no cursor — the action must be discoverable without it (visible caption or focus style). Reduced motion: label snaps instead of trailing, or native cursor retained. Arabic label text inside the pill: size for the longer word, keep joining intact. Never hide the cursor globally.

## Related

[Image trail](image-trail.md), [Cursor spotlight reveal](cursor-spotlight-reveal.md), [Specific action labels](specific-button-label.md).

## Evidence

[S169](../sources/S169.md). Caption/frame-mapped name and behaviour; no implementation tested.
