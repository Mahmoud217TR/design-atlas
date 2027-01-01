---
id: "impeccable"
title: "Impeccable"
kind: "reference"
summary: "Design skill for coding agents with a shared command vocabulary and a deterministic anti-slop detector."
tags: ["resources", "ai", "design-tools", "critique", "quality"]
aliases: ["impeccable-design", "pbakaus/impeccable"]
status: "researched"
source_ids: ["S028", "S143", "S186"]
updated: "2027-01-01"
---

# Impeccable

## Purpose and verified scope

First cataloged as an unresolved name in [S028](../sources/S028.md); identity resolved via [S143](../sources/S143.md) and primary sources checked 2026-12-25: Paul Bakaus's Apache-2.0 design skill for coding agents, free with a $20/mo Pro tier to skip initially. Current command form is `/impeccable <command> <target>` (the reel's `/impeccable-design` is an older naming, kept as alias). Mechanics: project context files (PRODUCT.md/DESIGN.md), a shared design vocabulary, and a deterministic detector (63 rules marketed; one December 2026 install listed 47 — version drift, pin and check `--list-rules`) runnable as CLI, agent hook and CI over HTML/CSS/JSX/TSX/Vue/Svelte. Creator claims such as tells-to-zero are examples, not guarantees.

## Benefit analysis

Checked 2026-12-25 against primary sources. Judged on what it adds and its benefit, not a feature inventory.

- **What it adds:** The referee in the loop. [Frontend Design](frontend-design.md) sets direction before building and [Unslop](unslop.md) audits after; Impeccable covers both ends plus the only deterministic, CI-runnable detector, so slop is caught on every agent edit rather than when someone remembers.
- **Benefit:** Vue files explicitly supported; DESIGN.md can encode dark-and-gold and RTL rules so agents stop re-deriving taste. Free tier is complete.
- **Costs/risks:** Its popularity means its anti-tells can become the new template if applied blindly; detector false positives need rendered-page scans; hooks/scripts run in the repo, so review before installing. No explicit Arabic/RTL rule claim found — encode RTL checks in DESIGN.md and verify detector behavior on Arabic pages. Atlas taste rules override generic guidance.
- **Verdict:** reach for it — default anti-slop layer for agent-built UI on the free tier.
- **Evidence:** https://github.com/pbakaus/impeccable · https://www.impeccable.style/pricing/

## Evidence

[S028](../sources/S028.md), [S143](../sources/S143.md). No installation or runtime test was performed.

## S186 provenance

Named in the unslop stack ([S186](../sources/S186.md)) as "24 commands, 62 slop checks, no API key" — caption is one rule stale against the 63 marketed above; verdict reach unchanged.
