---
id: "command-palette"
title: "Searchable command palette"
kind: "pattern"
summary: "Find and run commands through a searchable action surface."
tags: ["navigation", "search", "menus", "keyboard"]
aliases: ["slash commands", "command menu"]
status: "mapped"
source_ids: ["S085", "S088", "S096"]
updated: "2026-12-20"
---

# Searchable command palette

## Source observation

The general overview names a command palette. The menu poster describes a descending search field with staggered results. The AI overview includes slash-triggered commands in a composer.

## Adaptation and constraints

Treat the global panel and inline slash list as discovery variants. Support focus entry, keyboard result selection, Escape and focus return. Use real commands and clear disabled states; an auto-typed query in a demo is not required product behavior.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S085](../sources/S085.md), [S088](../sources/S088.md), [S096](../sources/S096.md). Read the source records for inspection scope and unfinished extraction.

## Related

[Search menu drop](search-menu-drop.md).
