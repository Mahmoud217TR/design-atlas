---
id: "scroll-service-row-expansion"
title: "Scroll-driven service-row expansion"
kind: "pattern"
summary: "Expand service rows along one axis as the visitor enters the section."
tags: ["animation", "scroll", "layout", "services"]
aliases: ["horizontal service-row expansion", "vertical service-row expansion"]
status: "mapped"
source_ids: ["S130"]
updated: "2026-12-24"
---

# Scroll-driven service-row expansion

## Source observation

Vooban is described as rows widening on scroll with large numbers; DHK Architects as rows growing vertically to expose imagery.

## Adaptation and constraints

Use a real list or grid with all service labels/links available without animation. Animate the intended axis and reserve sufficient space. For touch, reduced motion and short viewports, show readable static rows. Avoid scroll traps and unexpected target shifts.

The adaptation is a proposal, not source code or a claim that the original effect is implemented this way.

## Evidence

[S130](../sources/S130.md). No complete audiovisual review or runtime test was performed.
