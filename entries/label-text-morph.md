---
id: "label-text-morph"
title: "Label text morph on state change"
kind: "pattern"
summary: "A control label morphs into its completed-state wording with a checkmark, in place."
tags: ["animation", "microinteraction", "feedback", "confirmation"]
aliases: ["text morph"]
status: "mapped"
source_ids: ["S165"]
updated: "2026-12-29"
---

# Label text morph on state change

## What it does

Frame-observed: a "Sign in" label morphs into "Signed in" plus a checkmark inside the same control — the button itself reports the outcome instead of a toast elsewhere.

## Benefit and use when

Use for one-shot stateful actions (sign in, save, subscribe, copy) where the control remains on screen: feedback lands exactly where attention already is, and the resting label becomes the status. Beats a toast for state the user will re-read later; keep toasts for transient or off-screen results.

## Implementation sketch

Crossfade/slide between two stacked label spans (or per-character roll for short Latin labels) while the container width animates to the new label; checkmark draws via SVG stroke-dashoffset. Vue `<Transition>` / React state swap both suffice; keep the button disabled-or-reversible state explicit during and after.

## Constraints

Arabic: never split Arabic words into per-character spans — letterforms disconnect and shaping breaks; morph whole-word with crossfade/vertical slide, and let width animation follow RTL growth direction. Reduced motion: instant label swap. The completed state must be real (confirmed success) and exposed to assistive tech via aria-live or the button's accessible name changing.

## Evidence

[S165](../sources/S165.md), frame-mapped from sampled frames (muted, audio not transcribed). No runtime implementation was tested.
