---
id: "error-shake"
title: "Soft error shake"
kind: "pattern"
summary: "A wrong entry shakes its field once to signal rejection in place."
tags: ["animation", "microinteraction", "forms", "feedback"]
aliases: ["soft shake", "error shake", "validation shake"]
status: "mapped"
source_ids: ["S168"]
updated: "2027-01-01"
---

# Soft error shake

## What it does

Caption-named: a wrong answer shakes its box, once.

## Apply it

Benefit: immediate, localised rejection feedback. One short horizontal oscillation (a few px, decaying), triggered on failed validation together with a persistent inline error message and aria-invalid/describedby — the shake alone explains nothing. Never shake on every keystroke or loop it.

## Constraints

Reduced motion: no shake; rely on message, border and icon. Vestibular safety: keep amplitude small. Direction-neutral in RTL; error text placement follows logical layout. Do not use shake for destructive or payment failures where a clear message and recovery path matter more.

## Related

[Response feedback](response-feedback.md), [Submission pending state](submission-pending-state.md).

## Evidence

[S168](../sources/S168.md). Caption/frame-mapped name and behaviour; no implementation tested.
