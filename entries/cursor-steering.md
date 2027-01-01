---
id: "cursor-steering"
title: "Cursor steering"
kind: "pattern"
summary: "Scene elements rotate or lean to steer toward the cursor, like a vehicle following the pointer."
tags: ["animation", "pointer", "3d"]
aliases: ["cursor steering", "steer to cursor", "pointer steering"]
status: "mapped"
source_ids: ["S173"]
updated: "2027-01-01"
---

# Cursor steering

## What it does

Caption-named GetLayers section effect: cursor steering — an object (character, vehicle, camera) turns toward pointer position with lag, giving pursuit feel.

## Apply it

Benefit: playful agency in hero scenes without click targets. Lerp heading angle toward pointer bearing with capped turn rate; add banking/lean proportional to turn. Works in 2D transforms or a 3D scene camera.

## Constraints

Decorative: content and controls must not require steering. Reduced motion/touch: element rests at a composed angle. Avoid continuous rAF when pointer idle and tab hidden. Heading maths is physical; in RTL hero compositions check the rest pose still faces into the layout.

## Related

[Image trail](image-trail.md), [Cursor label](cursor-label.md), [GetLayers](getlayers.md).

## Evidence

[S173](../sources/S173.md). Caption/frame-mapped name and behaviour; no implementation tested.
