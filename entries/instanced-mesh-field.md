---
id: "instanced-mesh-field"
title: "Instanced mesh field"
kind: "pattern"
summary: "Thousands of repeated 3D objects rendered as one instanced draw call forming a field or pattern."
tags: ["3d", "animation", "performance", "webgpu"]
aliases: ["instanced meshes", "instancing", "instance field"]
status: "mapped"
source_ids: ["S173"]
updated: "2027-01-01"
---

# Instanced mesh field

## What it does

Caption-named GetLayers section effect: instanced meshes — many copies of one geometry (particles, tiles, flora) drawn in a single GPU instanced call, animated per-instance in shader.

## Apply it

Benefit: dense 3D texture at a fraction of naive draw-call cost; the honest way to do particle/field heroes in Three.js (InstancedMesh) or WebGPU. Per-instance colour/phase via instanced attributes; cap count by device tier and pause off-screen.

## Constraints

Reduced motion: static field or still image fallback; never gate content behind WebGL. Performance claims need device testing — instancing saves draw calls, not fill rate. Direction-neutral; text over the field needs a scrim for contrast.

## Related

[Three.js](three-js.md), [WebGPU showcase](webgpu-showcase.md), [GetLayers](getlayers.md).

## Evidence

[S173](../sources/S173.md). Caption/frame-mapped name and behaviour; no implementation tested.
