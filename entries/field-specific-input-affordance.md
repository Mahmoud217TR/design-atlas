---
id: "field-specific-input-affordance"
title: "Field-specific keyboard and autofill"
kind: "pattern"
summary: "Match mobile entry hints and autofill to the value users are entering."
tags: ["forms", "input", "mobile", "ux"]
aliases: ["numeric keyboard", "one-time-code autofill", "inputmode"]
status: "mapped"
source_ids: ["S119"]
updated: "2026-12-22"
---

# Field-specific keyboard and autofill

## What it does

The caption pairs verification-code entry with a numeric keyboard and one-time-code autofill. Treat these as input conveniences that reduce typing effort.

## Apply it

Choose keyboard hints and autofill semantics for the actual accepted format; some codes contain letters. Preserve leading zeros, paste and editing. A numeric keyboard hint does not validate the input, and code entry still needs actual server verification. Check device/browser support before promising autofill.

Related: [Password-to-code handoff](password-to-otp-handoff.md), [Input format guidance](input-format-guidance.md).

## Evidence

[S119](../sources/S119.md): caption only for this detail. Its slide, exact attributes and device behavior were not inspected.
