---
id: "marquee-rows"
title: "Marquee rows"
kind: "pattern"
summary: "Present repeating content in moving rows."
tags: ["animation", "layout", "marquee"]
aliases: []
status: "partial"
source_ids: ["S082", "S169", "S173"]
updated: "2027-01-01"
---

# Marquee rows

## Scope

The poster names marquee rows and shows several rows of repeated cards. Inspect direction, speed, pause behavior and whether continuous movement is necessary.

## Apply or research next

This is an interpretation of a named thumbnail, not a recovered implementation. Inspect the full example before precise reconstruction. Keep content readable, keyboard-operable and usable without decorative motion; the gated code was not accessed.

## Evidence

[S082](../sources/S082.md). Read those records for inspection scope.

## Marquee and curved marquee (S169, S173)

@buildwithkiran.ai names the plain marquee ([S169](../sources/S169.md)); GetLayers' sections library adds a **curved marquee** ([S173](../sources/S173.md)) — the row follows an arc/path (SVG textPath or per-item rotation along a curve). Curved variant: keep text baseline legible, pause on hover/focus, duplicate content aria-hidden, and freeze under reduced motion. Arabic text on a curve: shaping along textPath can break joining in some renderers — test with real Arabic, or curve Latin display words only. Direction: travel direction should follow reading direction and mirror in RTL.
