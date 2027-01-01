---
id: "text-mask-video"
title: "Video inside headline text"
kind: "pattern"
summary: "Headline letters act as a window with video playing inside the glyphs."
tags: ["animation", "typography", "hero", "video"]
aliases: ["text mask", "video text", "knockout text"]
status: "mapped"
source_ids: ["S169"]
updated: "2027-01-01"
---

# Video inside headline text

## What it does

Caption-named: the headline becomes a window with a video inside the letters (background-clip: text with a video layer, or SVG mask). Distinct from masked text reveal, which uncovers text; here the fill itself moves.

## Apply it

Benefit: one strong word carries brand + footage for hero sections. Implement with an SVG <text> mask over a muted looping video, or background-clip:text with an animated gradient if video weight is unjustified. Provide a solid-colour fallback frame and poster; pause off-screen and on reduced motion/data-saver.

## Constraints

Arabic: letterforms are joined and counters differ — mask legibility must be checked with the real Arabic word, and background-clip:text can clip diacritics; test line-height. Contrast of moving fill against background is unstable: keep a scrim or outline so the headline stays readable. The text must remain real text for AT/SEO, not only pixels.

## Related

[Masked text reveal](masked-text-reveal.md), [Looping video hero](looping-video-hero.md).

## Evidence

[S169](../sources/S169.md). Caption/frame-mapped name and behaviour; no implementation tested.
