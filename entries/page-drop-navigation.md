---
id: "page-drop-navigation"
title: "Page-drop navigation"
kind: "pattern"
summary: "Current page drops down while other pages appear above it, as a stack of page surfaces."
tags: ["animation", "navigation", "menus", "layout"]
aliases: ["page drop navigation"]
status: "mapped"
source_ids: ["S164"]
updated: "2026-12-25"
---

# Page-drop navigation

## What it does

Caption item 9: the whole page goes down and the other pages show up above it — destinations presented as stacked page surfaces (creator: "never seen a layout like it"). Distinct from [Reveal navigation drawer](reveal-drawer.md), which uncovers one menu surface; here multiple page previews are the menu.

## Benefit and use when

Use for small sites (portfolio, product microsite) where each destination can be previewed as a surface; spatial memory replaces a link list.

## Constraints

Menu must be fully keyboard-operable (open/close, focus trap or return, Escape), collapsed links out of the focus order, and usable with reduced motion as an instant state change. RTL: entry side, morph origin and travel direction mirror with inline direction — a right-side drawer in LTR is not automatically correct in Arabic. Page previews must be real links with names, not screenshot-only targets; keep the current page identifiable.

## Related

[Reveal navigation drawer](reveal-drawer.md), [Tile-grid navigation](tile-grid-navigation.md).

## Evidence

[S164](../sources/S164.md), caption-level only: pattern described by the creator; live example links were comment-gated ("NAV") and not requested, visuals not frame-inspected in this intake. No installation or runtime test was performed.
