---
id: "clear-toggle-state"
title: "Unambiguous toggle state"
kind: "pattern"
summary: "Make the current setting understandable at a glance."
tags: ["settings", "ux", "content", "accessibility", "switch", "visual-style"]
aliases: ["liquid glass toggle", "skeuomorphic switch", "neumorphic toggle", "pixel switch", "gooey toggle"]
status: "mapped"
source_ids: ["S036", "S046", "S073", "S093"]
updated: "2026-12-20"
---

# Unambiguous toggle state

## What it does

Combine position, labels and semantics so the state is not conveyed by color alone.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Label semantics

Name the setting itself, such as Email notifications, rather than a changing Enable/Disable command. Let the switch communicate its on/off state; use a brief description for the consequence.

## Evidence and next research

[S036](../sources/S036.md), [S046](../sources/S046.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Related

[Squashing toggle](toggle-squash.md), [Drawn success confirmation](checkmark-confirmation.md).

## Visual-treatment variants

The caption supplies eight skins: liquid glass, metal skeuomorphism, neumorphism, neo-brutalism, pixel, day/night, gooey and tactile 3D. Preserve one switch behavior and clear state across those visual variants; they are not eight new interaction mechanisms. Exact rendering and motion were not inspected.

Additional evidence: [S073](../sources/S073.md).


## Additional source variation

The inbox study applies a soft-surface switch to muting alerts. Keep the current mute state explicit; a pressed shadow alone must not carry the meaning.

Evidence: [S093](../sources/S093.md). These observations do not verify code, timing or production behavior.
