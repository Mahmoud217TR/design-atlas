---
id: "semantic-design-tokens"
title: "Semantic design tokens"
kind: "principle"
summary: "Map repeatable visual decisions to meaningful roles instead of scattered raw values."
tags: ["design-systems", "tokens", "theme", "documentation"]
aliases: []
status: "researched"
source_ids: ["S101"]
updated: "2026-12-20"
---

# Semantic design tokens

## Observed evidence

The system carousel points to token documentation. Fluent’s primary page distinguishes context-independent raw values from aliases that express a role; Atlassian’s system overview identifies tokens as foundations.

## Apply or research next

Define a small shared scale, then assign roles such as text, surface, border and state. Components should use the role appropriate to their meaning. Test actual theme pairings; the existence of tokens does not certify accessibility.

Adaptation advice is distinct from inspected source behavior. No working implementation has been tested.

## Evidence

[S101](../sources/S101.md). Read the source record for inspection scope and missing details.

## Related

[Component documentation](component-documentation.md), [Base and accent palette](base-and-accent-palette.md), [Spacing scale](spacing-scale.md).


## Primary reference scope

[Fluent token documentation](https://fluent2.microsoft.design/design-tokens/), checked 2026-12-20. Research scope is the distinction between global values and semantic aliases, not an audit of every token or implementation.
