---
id: "morphing-image-navigation"
title: "Morphing image navigation"
kind: "pattern"
summary: "Menu morphs open with images entering; choosing a link morphs again with new images."
tags: ["animation", "navigation", "menus", "images"]
aliases: ["morphing navigation"]
status: "mapped"
source_ids: ["S164"]
updated: "2026-12-25"
---

# Morphing image navigation

## What it does

Caption item 1: opening morphs the menu and brings images in; clicking a link morphs again with new images — imagery is part of navigation state, not decoration.

## Benefit and use when

Use for portfolio/studio sites where destinations are visual and few; the image change previews the destination before commitment.

## Constraints

Menu must be fully keyboard-operable (open/close, focus trap or return, Escape), collapsed links out of the focus order, and usable with reduced motion as an instant state change. RTL: entry side, morph origin and travel direction mirror with inline direction — a right-side drawer in LTR is not automatically correct in Arabic. Images need text alternatives or aria-hidden if purely decorative; preload to avoid morph jank.

## Related

[Pill-to-menu morph](pill-menu-morph.md), [Large-type navigation](large-type-navigation.md).

## Evidence

[S164](../sources/S164.md), caption-level only: pattern described by the creator; live example links were comment-gated ("NAV") and not requested, visuals not frame-inspected in this intake. No installation or runtime test was performed.
