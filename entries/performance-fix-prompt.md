---
id: "performance-fix-prompt"
title: "Performance-fix prompt pattern"
kind: "principle"
summary: "A structured prompt that makes an agent measure first, fix images/code/API caching, and report before/after numbers without changing design."
tags: ["performance", "frontend", "quality", "ai", "workflow"]
aliases: ["performance prompt", "site speed fix prompt", "web vitals prompt"]
status: "mapped"
source_ids: ["S171"]
updated: "2027-01-01"
---

# Performance-fix prompt pattern

## What it does

Frame-mapped full-screen prompt from @ud.builds: find the real cause without guessing; WebP + resize + width/height; lazy-load below fold; code-split; server-side cached API calls; dedupe loads; remove unused code/fonts/libraries; report before/after numbers; don't change how it looks. Paraphrased here, not copied as a gated prompt — it was shown in full on screen.

## Apply it

Judgement: unusually well-scoped for a reel prompt — measure-first and no-visual-change constraints are the valuable parts; the checklist itself is standard. Gaps to add before use: name the metric and budget (LCP/INP/CLS on a stated device/network), forbid hiding content to pass, require font-display/subsetting specifics for Arabic fonts, and check Laravel specifics (route/model caching, queue vs request work, Vite bundle analysis, image pipeline in storage) and Vue specifics (route-level chunks, hydration cost). 'Move API calls server-side' can hurt if it serialises waterfalls — demand evidence per call.

## Constraints

Benefit for Marlo: a reusable brief for agent performance passes on Laravel+Vue, provided numbers are verified independently (Lighthouse/WebPageTest) rather than trusted from the agent. RTL/Arabic: font subsetting must keep Arabic glyphs; image resizing must not crop text-bearing images. No motion/a11y trade-offs if the no-visual-change rule holds — verify focus states and contrast survived 'unused CSS' removal.

## Related

[Content-first loading](content-first-loading.md), [Geometry-matched skeleton](geometry-matched-skeleton.md).

## Evidence

[S171](../sources/S171.md). Caption/frame-mapped name and behaviour; no implementation tested.
