---
id: "expanding-search"
title: "Expanding search field"
kind: "pattern"
summary: "Unfold a search icon into an editable field."
tags: ["animation", "microinteraction", "search"]
aliases: []
status: "mapped"
source_ids: ["S001"]
updated: "2026-12-20"
---

# Expanding search field

## What it does

Expand the field and relocate its icon in a single transition; transfer focus once the input is usable.

## Apply it

Suggested implementation approach: specify the resting, active, interrupted and completed states first. Use the project's existing stack and provide a reduced-motion version with the same meaning. Exact durations and curves are not supplied as verified values.

## Evidence and next research

[S001](../sources/S001.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Search drop navigation](search-menu-drop.md), [Search history and suggestions](search-suggestions.md), [Visible removable filters](visible-filter-chips.md).
