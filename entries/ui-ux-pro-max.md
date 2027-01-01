---
id: "ui-ux-pro-max"
title: "UI UX Pro Max"
kind: "reference"
summary: "MIT agent skill generating design systems from searchable style/palette/type catalogues, with documented RTL tagging."
tags: ["resources", "ai", "design-tools", "design-systems", "workflow"]
aliases: ["ui-ux-pro-max", "nextlevelbuilder/ui-ux-pro-max-skill"]
status: "researched"
source_ids: ["S028", "S170", "S186"]
updated: "2027-01-01"
---

# UI UX Pro Max

## Identity and verified scope

Previously a partial name-only record from [S028](../sources/S028.md); named again in [S170](../sources/S170.md) (caption: 50 styles, fonts/colours, eight screen sizes). Identity resolved at primary source 2027-01-01: **nextlevelbuilder/ui-ux-pro-max-skill** on GitHub, MIT, ~177k stars (date-stamp; churns), actively maintained, free Basic tier with a paid Premium (uupm.cc; price not verified on primary pages here). It is an agent skill: a SKILL.md plus CSV design catalogues and a Python (stdlib-only, no network) BM25 search that generates a design system — pattern, style, palette, typography, effects, anti-patterns, pre-delivery checklist — before code. Primary README counts: 80 searchable styles (51 active), 194 industry reasoning rules/palettes, 74 font pairings, 34 landing patterns, 25 chart types, 141 UX guidelines, 23 stacks including Vue, Nuxt and Laravel. Install via Claude marketplace plugin, `ui-ux-pro-max-cli` (`uipro init`), or gh skill; Python 3 required. Caption numbers (50 styles / 8 sizes) are stale or creator-rounded against the README.

Notably, the README documents explicit RTL support: every style/product row carries an `rtl_level`, search accepts `--rtl` filters, previews can render `--lang ar --direction rtl`. That is a claim to smoke-test with real Arabic output, not proof — font pairings in particular must be checked for Arabic coverage, since most pairing catalogues are Latin-first.

## Benefit analysis

- **What it adds:** A searchable design-system *generator* at brief time. Against [Frontend Design](frontend-design.md) (direction-setting judgement, no database), [Impeccable](impeccable.md) (detector/referee after build) and [Unslop](unslop.md) (corrective audit), this is the lookup step before any of them: concrete palette/type/pattern candidates per industry instead of model recall. The RTL tagging, if it holds up, is something none of the other three document.
- **Benefit:** For client work across industries (QIT-style variety) it can shortlist a defensible system fast, in Vue/Laravel stacks, free and MIT. Dark+gold work still needs constraining — generated systems default to industry clichés unless the brief pins brand tokens.
- **Costs/risks:** BM25 keyword ranking is not taste; output needs the same review as any generated design, and popular-skill output risks a new house style (everyone's spa gets the same palette). Large skill triggers broadly and costs context. Premium upsell; Arabic font/RTL quality unverified by us. No install or runtime test performed.
- **Verdict:** reach for it as a brief-time lookup, paired with Frontend Design for direction and Unslop/Impeccable after — not as an autonomous designer. Smoke-test `--rtl=full` with an Arabic brief before trusting it on Arabic client work.
- **Evidence:** https://github.com/nextlevelbuilder/ui-ux-pro-max-skill (checked 2027-01-01).

## Evidence

[S028](../sources/S028.md), [S170](../sources/S170.md). Guide/start prompt comment-gated ("slop"), not requested.

## S186 provenance

Named in the seven-skill unslop stack in [S186](../sources/S186.md); caption counts are creator claims, not re-verified here; duplicate listing, provenance only. Full guide comment-gated ("UNSLOP"), not requested.
