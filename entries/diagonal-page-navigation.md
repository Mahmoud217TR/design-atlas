---
id: "diagonal-page-navigation"
title: "Diagonal full-screen navigation"
kind: "pattern"
summary: "Whole page moves diagonally as the menu enters diagonally, sharing one slanted motion axis."
tags: ["animation", "navigation", "menus", "geometry"]
aliases: ["diagonal full screen menu"]
status: "mapped"
source_ids: ["S164"]
updated: "2026-12-25"
---

# Diagonal full-screen navigation

## What it does

Caption item 7: the whole website moves down diagonally and the menu comes in diagonally too — page and menu share a slanted axis instead of axis-aligned slides.

## Benefit and use when

Use for bold campaign/studio sites where diagonal geometry is already in the brand; the shared axis makes the transition feel designed rather than defaulted.

## Constraints

Menu must be fully keyboard-operable (open/close, focus trap or return, Escape), collapsed links out of the focus order, and usable with reduced motion as an instant state change. RTL: entry side, morph origin and travel direction mirror with inline direction — a right-side drawer in LTR is not automatically correct in Arabic. Diagonal travel can induce motion discomfort — reduced-motion fallback is essential, and transformed page content must not create horizontal scrollbars.

## Related

[Push navigation drawer](push-drawer.md), [Reveal navigation drawer](reveal-drawer.md).

## Evidence

[S164](../sources/S164.md), caption-level only: pattern described by the creator; live example links were comment-gated ("NAV") and not requested, visuals not frame-inspected in this intake. No installation or runtime test was performed.
