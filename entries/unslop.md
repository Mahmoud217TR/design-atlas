---
id: "unslop"
title: "Unslop"
kind: "reference"
summary: "Named repository for AI-interface design review, plus a frame-mapped 20-rule unslop checklist."
tags: ["resources", "critique", "ai-design"]
aliases: ["heydamir/unslop"]
status: "mapped"
source_ids: ["S110", "S149", "S166", "S170", "S175", "S181", "S186"]
updated: "2027-01-01"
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

## S170 provenance

@cindiezhu's anti-generic stack ([S170](../sources/S170.md)) starts with Unslop (slop score, fix giveaways, leave good parts alone — creator claim), then [UI UX Pro Max](ui-ux-pro-max.md), then React Bits effects. Guide comment-gated ("slop"), not requested; which Unslop identity she means is not shown on screen.

## 17 anti-vibe-coded rules (S175)

Frame-mapped from @aimn.dev, "Hey Claude, don't let it look vibe coded" ([S175](../sources/S175.md)); skills/resources comment-gated ("DESIGN"), none named. Sibling checklist to the S166 twenty rules above — overlaps noted, additions are the value:

1. Line everything up — alignment discipline; cf. S166.17 align by eye (optical) — the pair means grid first, optical correction second. See [Optical alignment](optical-alignment.md).
2. Title and preview — every page/share gets a real title and social preview image. Addition.
3. Smooth, or none — motion either polished or absent; half-eased animation reads cheaper than none. Cf. S166.20 animate useful feedback.
4. One kind of grey — a single neutral ramp, not mixed warm/cool greys. Addition; cf. [Base and accent palette](base-and-accent-palette.md).
5. Button on one line — labels never wrap inside buttons; size for the longest label (Arabic labels included). Addition.
6. Soft gradients — low-contrast, few-stop gradients; cf. S166.13 remove embellishments.
7. Slash the zeros — slashed zero (0̸) in mono/code contexts to distinguish O/0. Addition; check the Arabic/mono font actually has the glyph, and never in Arabic-Indic numerals.
8. Fade it together — elements enter as a composed group, not piecemeal pops; cf. staggered reveal used sparingly.
9. Readable text — size/contrast floor; cf. S166.15, [Text contrast](text-contrast.md).
10. Use my colours — brand palette over model defaults; cf. S166.11 accent colour.
11. Keep the outline — visible focus outlines preserved, not removed for looks. Addition, accessibility-critical.
12. No side scroll — no horizontal overflow; test 320px and RTL mirroring, a common overflow source.
13. No thin small text — light weights at small sizes are illegible, doubly for Arabic; cf. rule 9.
14. Say what's wrong — error messages state the actual problem; cf. S166 form rules and [Website additions checklist](website-additions-checklist.md) item 16.
15. No jumping page — reserve space (images, fonts, skeletons); cf. S166.19 loading states, [Geometry-matched skeleton](geometry-matched-skeleton.md).
16. Coloured shadows — **conflicts** with [Two-layer shadow](two-layer-shadow.md)'s S145 rule (black at low opacity, never grey, because grey goes dirty on colour). Honest resolution: the two rules target different failures — S145 warns against grey/dirty halos; S175 presumably wants shadows tinted toward the surface/brand hue instead of flat black. A low-opacity shadow tinted with the background's hue can satisfy both; saturated coloured shadows on dark+gold would violate S145's intent. Treat as attributed disagreement, decide per surface, don't apply both blindly.
17. Hang the quotes — hanging punctuation: opening quotes hang outside the text block so the text edge stays straight. Addition; Arabic punctuation/quotation marks differ — apply only where the script's convention supports it.

Net additions over S166: title/preview, one grey ramp, one-line buttons, slashed zeros, keep the outline, no side scroll, no jumping page, hanging quotes. Same caveat as S166: review heuristics, not universal law or AI-authorship detection.

## 10 small UX rules (S181)

Frame-mapped from @aimn.dev ([S181](../sources/S181.md)); his scoring skill is comment-gated ("UX"), unnamed, not requested. Sibling checklist to the S166 twenty and S175 seventeen:

1. Let success breathe — hold the success state long enough to read.
2. Grow, don't swap — expand the element instead of replacing it; see [Growing card page](growing-card-page.md).
3. Blur between icons — cross-blur icon changes; see [Icon swap toggle](icon-swap-toggle.md).
4. Stretch at the end — slight overshoot/stretch on settle; see [Squash-stretch](squash-stretch.md).
5. Wipe it in — reveal with a wipe rather than a pop.
6. One star per scre… — label cropped in frame, completion unverified; evident reading is one focal element per screen, recorded as unverified.
7. Boring is good — default controls stay conventional.
8. Big and close — related targets large and near; see [Fitts targets](fitts-targets.md).
9. Fewer options — cut choices; see [Hick choices](hick-choices.md).
10. Under 400ms — feedback inside the Doherty threshold; see [Doherty threshold](doherty-threshold.md).

## S186 provenance

Named in the seven-skill unslop stack in [S186](../sources/S186.md); caption counts are creator claims, not re-verified here; duplicate listing, provenance only. Full guide comment-gated ("UNSLOP"), not requested.
