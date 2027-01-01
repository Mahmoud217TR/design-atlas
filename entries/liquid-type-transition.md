---
id: "liquid-type-transition"
title: "Liquid type page transition"
kind: "pattern"
summary: "Type melts/flows between pages with a liquid distortion."
tags: ["animation", "page-transition", "typography", "webgl"]
aliases: ["liquid type"]
status: "mapped"
source_ids: ["S178"]
updated: "2027-01-01"
---

# Liquid type page transition

## Benefit and use

A showpiece transition for creative portfolios; the melt signals craft before content loads. Cost is a shader or SVG filter pipeline.

## Apply it

Render title to texture/canvas or apply SVG turbulence displacement, animate distortion up to cover, swap, distort back down. Cap DPR and pause off-screen.

## Constraints

Distorted text is unreadable mid-transition: keep an accessible page title in DOM and announce route change. Arabic glyphs distort badly and joined forms smear — restrict to Latin display type or abstract shapes. Reduced motion: crossfade.

## Evidence

[S178](../sources/S178.md) frame-mapped name only.
