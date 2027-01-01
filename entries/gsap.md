---
id: "gsap"
title: "GSAP"
kind: "reference"
summary: "Scroll and timeline animation library; official skills cover ScrollTrigger pin/scrub and framework cleanup."
tags: ["resources", "animation", "scroll", "ai"]
aliases: ["greensock/gsap-skills", "ScrollTrigger"]
status: "researched"
source_ids: ["S038", "S110", "S139", "S148", "S159", "S167", "S179", "S203"]
updated: "2027-01-01"
---
# GSAP

## Purpose and verified scope

Slide 4 of [S167](../sources/S167.md) presented "GSAP ScrollTrigger" via gsap.com/scroll. Checked 2026-12-29: that URL is an official marketing landing page, not a skill or guide; canonical references are the ScrollTrigger docs and official `greensock/gsap-skills` (8 MIT skills including `gsap-scrolltrigger` cleanup and `gsap-frameworks` Vue lifecycle; 20,661 stars, pushed 2026-07-29). GSAP is 100% free including all former Club plugins since 3.13 (2025-04-29, Webflow), commercial use included, under a proprietary Standard no-charge license — not MIT; the only prohibition is a competing no-code visual animation builder. Library 33,343 stars, version 3.15.1 (2026-11-04).

## Benefit analysis

- **What it adds:** Scroll implementation mechanics — pin, scrub, timeline cleanup — where [Emil Kowalski skills](emil-kowalski-resources.md) judge motion and [LottieFiles tables](lottie-motion-design-skill.md) supply values. Official Vue lifecycle guidance removes the usual integration guesswork in Laravel+Vue.
- **Benefit:** The scoped default for scroll storytelling pages; install the skills only on GSAP pages.
- **Costs/risks:** SplitText character-splitting breaks Arabic letter joining — never char-split Arabic; horizontal scrub needs RTL sign checks. Proprietary license terms still apply despite zero price.
- **Verdict:** reach for it, scoped — pin/scrub scroll storytelling in Vue/Blade/React.
- **Evidence:** https://gsap.com/scroll ; https://github.com/greensock/gsap-skills

## Further source context

The caption names this resource as a starting point for components or motion. No additional implementation detail was established; provenance only.

Evidence: [S110](../sources/S110.md). Caption or sampled-frame evidence does not establish a working implementation.

Also named in the caption list of [S139](../sources/S139.md); provenance only. For a Vue/Blade-first alternative see [Anime.js](anime-js.md).

## December 25 provenance (S159)

Frame inspection shows GSAP presented with ScrollTrigger/ScrollSmoother demos as one of three recommended GitHub repos. Owners were not shown on screen; no new implementation detail established. Provenance only.

Evidence: [S159](../sources/S159.md).

## December 29 provenance (S167)

Slide 4 of the selected-skills carousel; identity and licensing verified above from primary sources.

Evidence: [S167](../sources/S167.md).

## S179 provenance

Named among five animation skills in [S179](../sources/S179.md); duplicate listing, provenance only.

## January 1 source variation

[S203](../sources/S203.md) (@saad.b.ai) lists this among 8 links to give Claude before building, with the advice to pick one hero moment and keep the rest calm — provenance only, verdict unchanged. Guide comment-gated ("MOTION"), not requested.
