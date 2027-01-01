---
id: "footer-reveal"
title: "Footer reveal"
kind: "pattern"
summary: "The footer is uncovered as the page content scrolls away over it."
tags: ["animation", "scroll", "footer"]
aliases: ["footer uncover"]
status: "mapped"
source_ids: ["S176"]
updated: "2027-01-01"
---

# Footer reveal

## Benefit and use

Makes the end of the page feel deliberate instead of abrupt, and gives a big wordmark footer a stage. Cheap: no library needed.

## Apply it

Fix the footer behind the main content (position sticky bottom / negative z-index within a wrapper), give main an opaque background and bottom margin equal to footer height, let scroll uncover it.

## Constraints

Footer links must stay keyboard-reachable in DOM order and visible when focused; do not trap focus behind the covering layer. On short pages or reduced motion, render a normal footer. Arabic wordmarks reveal the same way; check descenders are not clipped by the cover edge.

## Evidence

[S176](../sources/S176.md) frame-mapped name; see also [Footer treatment collection](footer-treatment-collection.md) and S187 footer patterns.
