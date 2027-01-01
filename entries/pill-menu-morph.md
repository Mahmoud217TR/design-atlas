---
id: "pill-menu-morph"
title: "Pill-to-menu morph"
kind: "pattern"
summary: "Transform compact pill navigation into a menu."
tags: ["animation", "navigation", "menus"]
aliases: ["button to panel"]
status: "mapped"
source_ids: ["S018", "S096", "S109", "S164", "S172"]
updated: "2027-01-01"
---

# Pill-to-menu morph

## What it does

Keep the compact navigation recognizable while its enclosing shape expands into the menu surface.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S018](../sources/S018.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.


## Additional source variation

The menu poster applies the same enclosing-surface transformation to a small action button becoming an options panel. Preserve the trigger’s spatial identity while content enters, and keep collapsed items out of the focus order.

Evidence: [S096](../sources/S096.md). These observations do not verify code, timing or production behavior.


## Further source context

The full-screen menu caption repeats this family. Its suggested use cases are design prompts, not universal suitability rules. Define dismissal, focus return and a reduced-motion state.

Evidence: [S109](../sources/S109.md). Caption or sampled-frame evidence does not establish a working implementation.

## December 25 variants (S164)

Caption lists three morph placements in this family: top morphing navigation (stays at top, grows into the menu with a little bounce), bottom morphing navigation (bar at the bottom grows up into the menu), and minimal top morph (small pill stretches into the menu). Same enclosing-surface transformation, different anchor — variants, not new patterns. Caption-level only; links comment-gated ("NAV"), not requested. Bottom-anchored morphs suit mobile-first marketing pages but must not fight OS gesture areas or sticky CTAs. RTL: pill anchor and growth direction mirror with inline direction.

Evidence: [S164](../sources/S164.md).

## Menu from the button (S172)

@aimn.dev's "menu from the button" ([S172](../sources/S172.md)): the menu grows out of its trigger button rather than appearing beside it — origin-anchored variant of this morph. Transform-origin at the button, content fades in after the surface mostly arrives; closing reverses into the button. RTL: origin follows the button's real position; panel alignment logical.
