---
id: "drawn-underline"
title: "Drawn underline"
kind: "pattern"
summary: "A link underline draws itself in on hover or focus instead of appearing."
tags: ["animation", "microinteraction", "typography"]
aliases: ["underline draw", "animated underline", "link underline"]
status: "mapped"
source_ids: ["S168"]
updated: "2027-01-01"
---

# Drawn underline

## What it does

Caption-named: the line draws itself under the link.

## Apply it

Benefit: cheap, legible affordance that reads crafted at near-zero cost. Use a background-size or scaleX transform on a pseudo-element with transform-origin at the inline-start edge; trigger on :hover and :focus-visible alike. For in-text links keep a resting underline or other non-colour cue — the draw is enhancement, not the only signal.

## Constraints

RTL: origin must be inline-start (right in Arabic) so the line grows with reading direction; use logical properties or [dir=rtl] origin flip. Reduced motion: underline appears instantly. Do not animate width (layout thrash); transform only.

## Related

[Active navigation indicator](active-indicator-glide.md).

## Evidence

[S168](../sources/S168.md). Caption/frame-mapped name and behaviour; no implementation tested.
