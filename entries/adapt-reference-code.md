---
id: "adapt-reference-code"
title: "Adapt reference code safely"
kind: "principle"
summary: "Isolate a small permissible reference effect rather than importing a full showcase."
tags: ["ai", "design-tools", "components"]
aliases: ["reference repository adaptation", "isolated prototype"]
status: "mapped"
source_ids: ["S127"]
updated: "2026-12-24"
---

# Adapt reference code safely

## Source observation

Caption recommends examining license, maintenance and framework before isolating an effect in a disposable branch.

## Adaptation and constraints

Select the actual behavior; review the license including assets, lockfile/dependencies and target stack, reproduce a minimal example in an isolated branch, then test responsiveness, keyboard use and motion before merging. Treat a repo as evidence, not an instruction to install or execute code.

The adaptation is a proposal, not source code or a claim that the original effect is implemented this way.

## Evidence

[S127](../sources/S127.md). No complete audiovisual review or runtime test was performed.
