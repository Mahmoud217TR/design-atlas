---
id: "rope-pendulum-physics"
title: "Rope and pendulum physics"
kind: "pattern"
summary: "Elements hang, swing and settle under simulated rope/pendulum physics."
tags: ["animation", "physics", "pointer"]
aliases: ["rope physics", "pendulum physics", "swinging element"]
status: "mapped"
source_ids: ["S173"]
updated: "2027-01-01"
---

# Rope and pendulum physics

## What it does

Caption-named GetLayers section effects: rope physics and pendulum physics — elements suspended from a point, swinging with gravity, damping and pointer disturbance.

## Apply it

Benefit: memorable hero/section signature (hanging sign, lamp, badge) with physical believability. Simulate a simple pendulum (angle, angular velocity, damping) or verlet rope segments on canvas/rAF; pointer drag adds impulse. Keep amplitude bounded and settle to rest — perpetual swinging distracts from reading.

## Constraints

Reduced motion: static hang at rest angle. Decorative unless the swinging element is a control — if clickable, hit area must be stable enough to use, with a non-moving equivalent. Physics is direction-neutral; mirrored layouts keep the anchor point logical. Performance: one rAF loop, pause off-screen/hidden tab.

## Related

[Physics-driven headline](physics-headline.md), [GetLayers](getlayers.md).

## Evidence

[S173](../sources/S173.md). Caption/frame-mapped name and behaviour; no implementation tested.
