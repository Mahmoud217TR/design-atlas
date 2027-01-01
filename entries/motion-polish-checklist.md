---
id: "motion-polish-checklist"
title: "Motion polish checklist"
kind: "checklist"
summary: "Ten named motion fixes that make agent-built UI feel smooth, not busy."
tags: ["animation", "critique", "ai-design"]
aliases: ["motion fixes", "polish prompt"]
status: "mapped"
source_ids: ["S177"]
updated: "2027-01-01"
---

# Motion polish checklist

## The ten fixes (S177)

Caption-mapped from @thedzianis ([S177](../sources/S177.md)); the combined prompt is comment-gated ("POLISH") and was not requested. Each fix is a constraint to give an agent, not an effect to add:

1. **Fast menus** — menus open near-instantly; no decorative delay on frequent actions.
2. **Short slide-ins** — small travel distance, quick settle.
3. **Crossfades** — prefer opacity crossfade over sliding whole panels.
4. **Tiny hover zoom** — scale barely above 1, if at all.
5. **Calm parallax** — low amplitude; see [Parallax layers](parallax-layers.md).
6. **One duration** — a single duration token family; see [Motion duration](motion-duration.md).
7. **Calm errors** — errors inform without shaking the whole form; contrast [Error shake](error-shake.md), once only.
8. **Two pulses** — attention pulses stop after two cycles.
9. **Late spinners** — delay spinner appearance so fast loads never flash one; see [Content-first loading](content-first-loading.md).
10. **Slow tickers** — number tickers ease out slowly enough to read; see [Rolling numbers](rolling-numbers.md).

## Benefit and use

This is the restraint counterpart to the named-effect lists (S168/S169/S176): paste the constraints into an agent brief so generated motion stays quiet. It complements [Emil Kowalski resources](emil-kowalski-resources.md) judgement and [Impeccable](impeccable.md) detection rather than replacing either.

## Constraints

Heuristics, not standards: durations and amplitudes still need project tokens and reduced-motion equivalents. Arabic text must not be letter-split for slide-ins; animate whole blocks.
