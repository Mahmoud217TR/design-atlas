---
id: "layered-drawer-navigation"
title: "Layered drawer navigation"
kind: "pattern"
summary: "Menu descends from the top in successive colored layers, one after another."
tags: ["animation", "navigation", "menus"]
aliases: ["layered drawer"]
status: "mapped"
source_ids: ["S164"]
updated: "2026-12-25"
---

# Layered drawer navigation

## What it does

Caption item 3: the menu comes down from the top in a few layers of color, sequenced one after the other, before links settle.

## Benefit and use when

Use when brand palette can carry the moment (layered brand colors/gold strata on dark) and the menu is a deliberate brand beat, not a utility.

## Constraints

Menu must be fully keyboard-operable (open/close, focus trap or return, Escape), collapsed links out of the focus order, and usable with reduced motion as an instant state change. RTL: entry side, morph origin and travel direction mirror with inline direction — a right-side drawer in LTR is not automatically correct in Arabic. Layer sequence must not delay link availability; keep total entrance short and interruptible.

## Related

[Curtain navigation reveal](curtain-menu.md), [Blinds menu reveal](blinds-menu-reveal.md).

## Evidence

[S164](../sources/S164.md), caption-level only: pattern described by the creator; live example links were comment-gated ("NAV") and not requested, visuals not frame-inspected in this intake. No installation or runtime test was performed.
