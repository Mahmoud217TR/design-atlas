---
id: "refero-styles"
title: "Refero Styles"
kind: "reference"
summary: "Measured, role-annotated design systems extracted from shipped product sites, exportable as DESIGN.md."
tags: ["resources", "website-reference", "design-systems", "design-tools", "documentation"]
aliases: ["styles.refero.design", "DESIGN.md library"]
status: "researched"
source_ids: ["S081", "S147", "S163"]
updated: "2026-12-25"
---

# Refero Styles

## Purpose and verified scope

Named in frames in [S147](../sources/S147.md). Primary site, docs and terms checked 2026-12-25: a beta directory of AI-readable design systems extracted from real product pages — color roles, typography with free fallback fonts, spacing, surfaces, component treatments, do/don't guidelines — with DESIGN.md export for coding agents and a paid MCP. Browsing is free; exact Pro price was not readable in primary text (secondary reports about $17/mo; unverified), Syria payment unverified. Vendor counts (2,000+ styles) are its own.

## Terms and trademark guardrail

Exports are references for your own design work. Copying a guide grants no rights to third-party images, logos, fonts or code; learning from a style is licensed, wearing it is not. Extract roles and relationships — canvas/card hierarchy, accent discipline, radius system, type-scale ratio — then re-skin with own brand tokens and licensed or free fonts, keep attribution in research notes, and never ship logos, screenshots or copy. Measurements are interpreted extractions, not official brand guidelines, and can go stale.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** Measured evidence of how shipped products compose color, type and spacing — the input layer DESIGN.md workflows usually lack. Direction skills ([Impeccable](impeccable.md), [Frontend Design](frontend-design.md)) teach how to choose; Refero gives real systems to choose from.
- **Benefit:** Free browsing is a strong taste-calibration library for QIT/portfolio direction and client moodboards; tokens translate to Tailwind/Vue/Blade trivially. Paid MCP only pays off if agent design research becomes weekly.
- **Costs/risks:** Brand-clone temptation is the core hazard (see guardrail). Beta, interpreted values — verify against the live site before building. Mostly LTR desktop marketing pages; type scales and tracking do not transfer to Arabic script, so use for layout/color roles and re-derive Arabic type separately.
- **Verdict:** reach for it on the free tier as research input (roles, not brands); know it exists for paid Pro/MCP until volume, price and payment are verified.
- **Evidence:** https://styles.refero.design · https://doc.refero.design/legal/terms-of-use

## Evidence

[S081](../sources/S081.md), [S147](../sources/S147.md). No subscription, export or integration was tested.

## Related

[Component specification and handoff](component-documentation.md), [Coherent brand language](coherent-brand-language.md), [Refero](refero.md).

## December 25 Arabic-reel provenance (S163)

An Arabic reel (@ahmed.aaddel, overlay "سر تصميم 2000 موقع عالمي مجانا" — the secret of designing 2,000 world-class sites free) walks styles.refero.design: "High-quality DESIGN.md examples for AI agents", "Browse 2,000+ AI-readable design systems" (creator/vendor claim, recorded as such), style filters (Brutalist UI, Retro Digital, Monospace UI, Organic Modern, Experimental Type, Monochrome, Muted Luxury, Vibrant Brand), and an Apple detail page (Apple Blue #0071e3, SF Pro, DESIGN.md / Tailwind v4 / CSS Variables / Design Tokens, Copy .md). It then feeds a DESIGN.md to a coding tool (name illegible in frames) with the Arabic prompt "اعملي موقع بنفس التصميم ده" (make me a site with this same design). Frame-mapped, audio not transcribed; no other tool named.

This is exactly the brand-clone usage the guardrail above warns against: extract roles and relationships, re-skin with own tokens and licensed/free fonts, never ship the named brand's identity, logos or copy. The Arabic prompt workflow itself is notable — DESIGN.md as a language-agnostic design brief — but Arabic type/RTL still must be re-derived, not inherited from an LTR extraction.

Evidence: [S163](../sources/S163.md).
