---
id: "password-to-otp-handoff"
title: "Password-to-OTP handoff"
kind: "pattern"
summary: "Carry visual continuity from password entry into code verification."
tags: ["animation", "forms", "authentication", "continuity"]
aliases: ["dots to OTP", "multi-step login transition"]
status: "mapped"
source_ids: ["S074"]
updated: "2026-12-20"
---

# Password-to-OTP handoff

## Scope

The caption describes password dots moving into OTP boxes, followed by code digits resolving into a success mark. This is a transition between authentication steps, distinct from revealing a password inside one field.

## Apply or research next

Keep actual verification state separate from decoration. Support pasting, autofill, keyboard navigation, error recovery and reduced motion. Show success only after the verification service confirms it; timing and implementation remain untested.

## Evidence

[S074](../sources/S074.md). Read those records for inspection scope.

## Related

[Continuous password reveal](password-reveal-continuity.md), [Drawn success confirmation](checkmark-confirmation.md).
