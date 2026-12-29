---
id: "edge-glow-loading"
title: "Edge-glow loading indicator"
kind: "pattern"
summary: "A glow travels the screen or card edge while work is in progress."
tags: ["animation", "microinteraction", "loading", "feedback"]
aliases: ["edge glow"]
status: "mapped"
source_ids: ["S165"]
updated: "2026-12-29"
---

# Edge-glow loading indicator

## What it does

Frame-observed: an orange glow travels around the phone's edge while a "Just a moment" state loads — progress communicated at the periphery instead of a spinner in the content area.

## Benefit and use when

Use for full-screen or sheet-level waits (auth, checkout, AI generation) where a centered spinner would block or cheapen the surface: the content stays visible, the wait stays ambient. Especially apt on dark UI, where a gold edge glow reads as brand rather than chrome. Do not use as the only progress signal for long or indeterminate-critical waits.

## Implementation sketch

Framework-agnostic: an absolutely-positioned inset overlay with a conic-gradient masked to a 1–2px border ring, rotating the gradient angle (CSS `@property` or a transform on an oversized layer); Vue/React only toggle the loading class. Pair with real state — start/stop with the request, never loop past completion.

## Constraints

RTL: travel direction should mirror with reading direction if it implies progress; a purely ambient loop may keep one direction, but decide deliberately. Reduced motion: static edge tint plus text status. Keep a text/aria-live status ("Loading…") — glow alone is not accessible feedback. Watch OLED/battery cost of full-screen blur glows on low-end Android; prefer border-ring gradients over large box-shadows.

## Evidence

[S165](../sources/S165.md), frame-mapped from sampled frames (muted, audio not transcribed). No runtime implementation was tested.
