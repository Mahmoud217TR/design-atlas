---
id: "web-app-patterns"
title: "Web app patterns"
kind: "checklist"
summary: "Nine named web-app patterns mapped to atlas entries and gaps."
tags: ["layout", "dashboard", "saas"]
aliases: ["app patterns"]
status: "mapped"
source_ids: ["S185"]
updated: "2027-01-01"
---

# Web app patterns

## The nine (S185)

Frame-mapped from @uirazzak ([S185](../sources/S185.md)). Naming the pattern is the value; most already have atlas entries:

1. **Sidebar** — [Floating sidebar](floating-sidebar.md), [Two-level sidebar](two-level-sidebar.md), [Icon rail](icon-rail.md). In RTL the sidebar sits right; collapse direction mirrors.
2. **Command Palette** — [Command palette](command-palette.md).
3. **Modal** — centred, blocking, focus-trapped; contrast drawer below. See [Overlay drawer](overlay-drawer.md) for the drawer half.
4. **Side Drawer** — edge-anchored, often non-blocking; enters from the inline-end side in RTL. See [Push drawer](push-drawer.md).
5. **Kanban Board** — columns of draggable cards; no dedicated entry yet (gap). Drag needs keyboard alternative and RTL column order follows workflow direction.
6. **Data Table** — [Responsive data tables](responsive-data-tables.md).
7. **Bulk Actions** — selection bar appearing on multi-select; no dedicated entry yet (gap). Keep count and destructive action explicit; Arabic pluralisation for counts.
8. **Tooltip** — hover/focus hint, never the only label; no dedicated entry yet (gap). Must trigger on keyboard focus and dismiss on Escape.
9. **Inline Edit** — click-to-edit in place with explicit save/cancel; no dedicated entry yet (gap). Preserve validation and undo; Arabic text fields need correct direction per field.

## Benefit and use

A naming checklist for agent briefs on Laravel/Vue admin and SaaS screens: ask for the pattern by name instead of describing layout from scratch. Gaps above are candidates for future entries when a source shows behaviour, not placeholders.
