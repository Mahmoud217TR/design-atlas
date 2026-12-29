---
id: "genie-dismiss"
title: "Genie-effect dismiss"
kind: "pattern"
summary: "A card warps and is sucked toward its dismissal point as it closes."
tags: ["animation", "microinteraction", "menus", "feedback"]
aliases: ["genie effect"]
status: "mapped"
source_ids: ["S165"]
updated: "2026-12-29"
---

# Genie-effect dismiss

## What it does

Frame-observed: on close, the card deforms and is sucked/warped away toward a point, macOS-genie style, instead of fading or sliding flat.

## Benefit and use when

Use sparingly for dismissing cards/sheets whose origin or destination matters (minimise to dock, archive to a tray): the warp explains where it went. It is a signature move, not a default — overuse reads as toy-like in dense product UI.

## Implementation sketch

True genie needs mesh deformation (SVG filter displacement, canvas/WebGL, or clip-path + scale/skew approximation). Cheap approximation: transform-origin at the destination point, scaleY/scaleX with skew and border-radius increase over ~300ms. Vue/React: run on the leave transition; keep the element out of layout flow during exit.

## Constraints

RTL: the suction point mirrors to the destination's actual position (e.g. tray at inline-end). Reduced motion: fade/scale only. Focus must move predictably after dismissal — the animation must not strand keyboard users. Performance: filter-based warps on large cards jank on low-end Android; cap card size or use the transform approximation.

## Evidence

[S165](../sources/S165.md), frame-mapped from sampled frames (muted, audio not transcribed). No runtime implementation was tested.
