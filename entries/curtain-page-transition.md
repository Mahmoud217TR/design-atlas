---
id: "curtain-page-transition"
title: "Curtain page transition"
kind: "pattern"
summary: "A solid colour panel sweeps up to cover the screen and reveals the new page behind it."
tags: ["animation", "transition", "navigation"]
aliases: ["curtain transition", "colour sweep page"]
status: "mapped"
source_ids: ["S168", "S178"]
updated: "2027-01-01"
---

# Curtain page transition

## What it does

Caption-named: one colour sweeps up and the new page is behind it. Distinct from the curtain navigation reveal, which uncovers a menu; here the panel masks a route change.

## Apply it

Benefit: hides loading/layout settle behind a branded beat; the sweep colour can carry the dark+gold identity. Sequence: panel covers (route swaps underneath, scroll resets) → panel exits. Cap total time; if data is slow, the curtain must not become a fake loader — show real progress or delay the cover until ready.

## Constraints

Reduced motion: fade or cut. The panel is decorative: aria-hidden, pointer-events none after exit, and never traps focus. Vertical sweep is direction-neutral for RTL; a side sweep must mirror with dir.

## Related

[Curtain navigation reveal](curtain-menu.md), [Page slide transition](page-slide-transition.md).

## Evidence

[S168](../sources/S168.md). Caption/frame-mapped name and behaviour; no implementation tested.

## S178 variants

"Curved Wipe", "Label Curtain" and "Soft Wipe" in [S178](../sources/S178.md) are curtain-family variants (curved/soft edge, page-name label on the curtain); provenance and variant notes only.
