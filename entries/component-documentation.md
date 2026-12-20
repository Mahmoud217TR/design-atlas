---
id: "component-documentation"
title: "Component specification and handoff"
kind: "checklist"
summary: "Document component parts, tokens and content rules for consistent reuse."
tags: ["design-systems", "components", "documentation", "handoff"]
aliases: ["component anatomy", "design specs", "Figma handoff"]
status: "mapped"
source_ids: ["S046", "S101"]
updated: "2026-12-20"
---

# Component specification and handoff

## What it does

Make component anatomy and design decisions explicit so teammates can implement and maintain the same component. Observed examples name the switch parts, specify spacing and token mappings, and explain label wording.

## Reusable checklist

Suggested handoff structure, extending the observed examples:

- Purpose and appropriate uses.
- Named parts, with required and optional elements identified.
- Token names alongside spacing, typography, color and shape values.
- State and interaction behavior, including keyboard, focus and unavailable states.
- Content rules and examples that explain the outcome.

The state/interaction checklist is a suggested extension; it was not verified as a complete section of this reel. Link each decision to the current component and avoid treating screenshot measurements as universal defaults.

## Evidence and next research

[S046](../sources/S046.md): public caption and sampled anatomy, spacing and content frames. No complete audiovisual review, source Figma file or implemented component was inspected.

## Related

[Consistent spacing scale](spacing-scale.md), [Comfortable hit areas](touch-target-sizing.md), [Unambiguous toggle state](clear-toggle-state.md), [Specific action labels](specific-button-label.md).


## Further source context

The three design-system references give concrete places to study foundations, component guidance and handoff. Keep the system reference distinct from a single reusable interaction; token roles and documented states belong in the component specification.

Evidence: [S101](../sources/S101.md). This does not verify a working implementation.
