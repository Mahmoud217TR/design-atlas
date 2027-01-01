---
id: "postels-law"
title: "Postel's Law"
kind: "principle"
summary: "Be liberal in what you accept, conservative in what you send."
tags: ["ux", "psychology", "forms"]
aliases: []
status: "mapped"
source_ids: ["S191"]
updated: "2027-01-01"
---

# Postel's Law

## Principle

Be liberal in what you accept, conservative in what you send. Example: Auto-formatting a phone number beats rejecting it in the S191 example. ([S191](../sources/S191.md), wrong-vs-right carousel).

## Apply it

Accept varied input formats (spaces, +963/0 prefixes, Arabic-Indic digits) and normalise server-side; output one canonical format. Pair with [Forgiving input](forgiving-input.md), [Input format guidance](input-format-guidance.md), [Recoverable errors](recoverable-errors.md). Liberal acceptance never means skipping validation of meaning.

## Constraints

A named heuristic from UX-psychology lists, not a measured law for every audience; validate on the actual flow. See [Laws of UX](laws-of-ux.md) for the collection entry.
