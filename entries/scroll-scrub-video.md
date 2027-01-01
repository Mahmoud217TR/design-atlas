---
id: "scroll-scrub-video"
title: "Scroll-scrubbed video"
kind: "pattern"
summary: "Video playback position is bound to scroll, so scrolling plays and reverses it."
tags: ["animation", "scroll", "video"]
aliases: ["scroll scrub", "scrub video", "scroll-driven video"]
status: "mapped"
source_ids: ["S169", "S176"]
updated: "2027-01-01"
---

# Scroll-scrubbed video

## What it does

Caption-named: the video only plays when you scroll — currentTime mapped to section progress.

## Apply it

Benefit: product/story beats under user control, reversible. Use a short, keyframe-dense encode (frequent keyframes or image-sequence/canvas for smoothness), preload metadata, and lerp currentTime toward target to avoid judder. Poster frame carries the message if video fails.

## Constraints

Reduced motion/data-saver: static poster with captions. Seeking cost on low-end Android is real — test on device class, keep resolution modest. Provide the same information as text; scrubbed video is not a substitute for content. Direction-neutral; progress indicator mirrors in RTL if placed inline.

## Related

[GSAP](gsap.md), [Looping video hero](looping-video-hero.md).

## Evidence

[S169](../sources/S169.md). Caption/frame-mapped name and behaviour; no implementation tested.

## S176 variant

"Video Reveal" in [S176](../sources/S176.md) maps to scroll-scrubbed/revealed video here; provenance only.
