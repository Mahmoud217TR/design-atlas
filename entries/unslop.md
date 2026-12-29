---
id: "unslop"
title: "Unslop"
kind: "reference"
summary: "Named repository for AI-interface design review, plus a frame-mapped 20-rule unslop checklist."
tags: ["resources", "critique", "ai-design"]
aliases: ["heydamir/unslop"]
status: "mapped"
source_ids: ["S110", "S149", "S166"]
updated: "2026-12-29"
---

# Unslop

## Source scope

The caption recommends Unslop; the sampled frame supplies github.com/heydamir/unslop. That public repository identity was checked. Stars and licensing badges in the video were not audited.

## Apply or research next

Project: https://github.com/heydamir/unslop . Read current instructions, licensing and scope before adoption. No installation, redesign evaluation or quality claim was verified.

Advice is a proposed handoff, not recovered source code. No implementation was tested.

## Evidence

[S110](../sources/S110.md). Read the source record for inspection limits.

## 20-rule checklist (S166)

Frame-mapped from @charles.unemployed, "20 Ways to Unslop AI Designs" ([S166](../sources/S166.md)); his skill is comment-gated and no repo was shown, so identity with heydamir/unslop above is **unverified** — treat this as a critique checklist, not that project's rule set. The existing entry previously carried no rules, so all twenty are additions here; overlaps with other atlas entries are cross-linked instead of duplicated.

1. Delete filler badges.
2. Drop redundant labels.
3. Unitalicize random words.
4. Mono only where needed.
5. Use a design system.
6. Show the actual product — see [Product-specific imagery](product-specific-imagery.md).
7. Enlarge the main feature.
8. Group with spacing — see [Spacing scale](spacing-scale.md).
9. Make headlines specific.
10. Emphasize the CTA.
11. Add an accent colour — see [Base and accent palette](base-and-accent-palette.md).
12. Keep icons consistent.
13. Remove embellishments.
14. Inner radius = outer radius − padding (final letter cropped in frame; evident reading). Nested corners stay concentric only when the inner radius shrinks by the padding; clamp at 0.
15. Improve text contrast — see [Text contrast](text-contrast.md).
16. Wrap headlines properly.
17. Align by eye, not pixels — see [Optical alignment](optical-alignment.md).
18. Use tabular nums for changing/columnar figures (`font-variant-numeric: tabular-nums`) so digits stop jittering; verify the Arabic font actually ships tabular Arabic-Indic figures before relying on it, and keep Latin digits tabular in mixed RTL tables.
19. Add loading states — see [AI work status](ai-work-status.md), [Content-first loading](content-first-loading.md).
20. Animate useful feedback — see [Response feedback](response-feedback.md); decoration-only motion is the slop this rule targets.

Rules 14, 17 and 18 are the most mechanically checkable additions (concentric radius formula, optical alignment, tabular figures); the rest are judgement heuristics — apply as review prompts, not universal law, and never as AI-authorship detection.
