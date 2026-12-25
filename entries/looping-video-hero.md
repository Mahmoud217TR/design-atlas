---
id: "looping-video-hero"
title: "Looping video hero background"
kind: "pattern"
summary: "Use a short pre-rendered visual loop instead of an unnecessary interactive 3D renderer."
tags: ["hero", "animation", "video", "performance"]
aliases: ["cinematic video hero", "video background"]
status: "mapped"
source_ids: ["S135", "S157"]
updated: "2026-12-25"
---

# Looping video hero background

## Source observation

Caption describes assembling cinematic website headers primarily with looping footage behind the hero instead of drawing every frame with WebGL. It warns that repeated video backgrounds can slow loading.

## Adaptation and constraints

Use footage only when the experience does not require user-controlled 3D. Keep semantic headline and actions outside the clip, ensure contrast with an overlay or copy zone, create a legible poster frame, compress appropriate renditions, and offer static/reduced-motion fallback. Respect playback preferences and test real mobile loading; never embed essential copy in video or autoplay sound.

The adaptation is a proposal, not source code or a claim that the original effect is implemented this way.

## Evidence

[S135](../sources/S135.md). No complete audiovisual review or runtime test was performed.

## Abstract video hero variant (S157)

Caption names an "abstract video hero" at orchid.ai — the same pre-rendered-loop mechanism with abstract rather than product footage. Caption-level only; the live site was not inspected. Abstract loops suit AI/brand heroes where no product visual exists, but carry the same weight/autoplay/reduced-motion constraints as the parent pattern.

Evidence: [S157](../sources/S157.md).
