---
id: "hold-to-delete"
title: "Hold to delete"
kind: "pattern"
summary: "Pressing and holding fills a progress ring; completing the hold deletes, releasing cancels."
tags: ["animation", "microinteraction", "gestures", "feedback"]
aliases: ["hold to delete", "press and hold delete", "long press delete"]
status: "mapped"
source_ids: ["S172"]
updated: "2027-01-01"
---

# Hold to delete

## What it does

Frame-mapped name: destructive action armed by sustained press with visible progress.

## Apply it

Benefit: deliberate friction without a modal for frequent destructive actions. Ring/bar fills over ~600–1000ms; release, pointer-leave or Esc cancels and drains. Announce via aria-live on completion and offer undo where possible — hold-to-confirm is not a substitute for recoverability on high-stakes data.

## Constraints

Accessibility: keyboard equivalent required (focus + hold Enter/Space with same progress, or a plain confirm dialog alternative); motor impairments may make holding hard — never the only path. Reduced motion: progress still shown (it is information), without decorative extras. Ring sweep direction: mirror start angle in RTL if it reads as progress direction.

## Related

[Confirmation patterns in website additions checklist](website-additions-checklist.md), [Response feedback](response-feedback.md).

## Evidence

[S172](../sources/S172.md). Caption/frame-mapped name and behaviour; no implementation tested.
