---
id: "growing-card-page"
title: "Growing card into page"
kind: "pattern"
summary: "A tapped card expands into the destination page, preserving identity across the route change."
tags: ["animation", "transition", "cards", "navigation"]
aliases: ["expanding card", "card to page", "growing card"]
status: "mapped"
source_ids: ["S168"]
updated: "2027-01-01"
---

# Growing card into page

## What it does

Caption-named: tap a card and it opens into the page. The card surface, image and title travel to their places in the destination instead of a hard cut.

## Apply it

Benefit: orientation — the user sees where the page came from, which suits portfolio/project grids. Implement with the View Transitions API shared-element names or FLIP (measure card rect, animate a clone to the hero rect, then reveal the route); Vue Router and Blade page loads both work if the clone layer sits above routing. Keep duration short and interruptible; deep-link/back must land on the final state instantly.

## Constraints

RTL: expansion origin follows the tapped card's real rect, so no mirroring logic beyond logical layout; title text must not be letter-split (Arabic joining breaks). Reduced motion: crossfade or cut. Focus moves to the page heading, not the clone.

## Related

[Shared-element transition](shared-element-transition.md), [Scroll-linked card zoom](scroll-card-zoom.md).

## Evidence

[S168](../sources/S168.md). Caption/frame-mapped name and behaviour; no implementation tested.
