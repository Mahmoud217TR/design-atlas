---
id: "diagram-design"
title: "Diagram Design"
kind: "reference"
summary: "Agent skill producing brand-matched editorial diagrams as self-contained HTML and inline SVG."
tags: ["resources", "ai", "design-tools", "documentation", "diagrams"]
aliases: ["cathrynlavery/diagram-design", "diagramdesign.dev"]
status: "researched"
source_ids: ["S167", "S186"]
updated: "2027-01-01"
---

# Diagram Design

## Purpose and verified scope

Slide 8 of [S167](../sources/S167.md). Checked 2026-12-29: Cathryn Lavery (LittleMight), MIT, 84,689 stars, 727 commits, hyperactively maintained. Official install `npx skills add cathrynlavery/diagram-design` plus plugin marketplaces. The slide's 44-vs-45 discrepancy is resolved as both stale: live count is 54 diagram types, consistent across repo, README, SKILL.md, site and exactly 54 type references — it churns fast, so date-stamp, never hard-code. Output is self-contained HTML + inline SVG with dark variant, graphite preset, brand onboarding, SVG/PNG/PDF export, draw.io/Mermaid/Excalidraw/PlantUML redraw-import and geometry self-checks.

## Benefit analysis

- **What it adds:** Static editorial diagrams (architecture, sequence, ER and 51 more types) matched to a brand profile — dark+gold onboarding fits Marlo's aesthetic directly. Complementary to [Visualize](visualize.md): editorial diagrams here, interactive narrated explainers there.
- **Benefit:** Laravel architecture/ER/sequence diagrams for portfolio, docs and client work at zero cost; ownable SVG output.
- **Costs/risks:** Arabic/RTL is untested — non-Latin guidance covers Korean/Chinese/Cyrillic only; run one Arabic smoke-test diagram before Arabic client use. Their own advice: Mermaid for sprint-churned in-repo diagrams.
- **Verdict:** reach for it — default for polished static diagrams.
- **Evidence:** https://diagramdesign.dev ; https://github.com/cathrynlavery/diagram-design

## Evidence

[S167](../sources/S167.md). No installation or runtime test was performed.

## S186 provenance

Named in the seven-skill unslop stack in [S186](../sources/S186.md); caption counts are creator claims, not re-verified here; duplicate listing, provenance only. Full guide comment-gated ("UNSLOP"), not requested.
