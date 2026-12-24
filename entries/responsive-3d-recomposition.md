---
id: "responsive-3d-recomposition"
title: "Responsive 3D hero recomposition"
kind: "pattern"
summary: "Recompose a 3D scene, copy and interaction for different viewport proportions."
tags: ["hero", "3d", "animation", "layout", "mobile", "responsive"]
aliases: ["mobile 3D hero", "portrait camera composition"]
status: "mapped"
source_ids: ["S128"]
updated: "2026-12-24"
---

# Responsive 3D hero recomposition

## Source observation

Caption contrasts simply scaling a landscape hero down with directing the scene again for a tall phone: camera, object placement, copy zone and input method can change.

## Adaptation and constraints

Design mobile and desktop compositions independently: retain a clear focal object and visible CTA, use breakpoint-aware camera/positioning, test touch and landscape orientation with actual devices. Provide a static still or simpler scene for reduced motion and constrained hardware; do not require tilt or prevent page scrolling.

The adaptation is a proposal, not source code or a claim that the original effect is implemented this way.

## Evidence

[S128](../sources/S128.md). No complete audiovisual review or runtime test was performed.
