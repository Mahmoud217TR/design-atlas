---
id: "text-contrast"
title: "Measured text contrast"
kind: "principle"
summary: "Measure foreground/background contrast instead of guessing."
tags: ["accessibility", "color", "typography"]
aliases: ["gray text", "WCAG contrast"]
status: "researched"
source_ids: ["S030", "S042", "S090"]
updated: "2026-12-20"
---

# Measured text contrast

## What it does

The observed comparison shows #777777 on white at about 4.48:1 and #767676 at about 4.54:1. Similar-looking colors can fall on opposite sides of the normal-text threshold. A later caption reinforces using a checker.

## Apply it

Suggested application: adapt this concept to the actual task and content, then check it with representative states and viewport sizes. The note records a reusable idea, not a ready-made implementation.

## Constraints

W3C SC 1.4.3: normal text requires at least 4.5:1; large text at least 3:1, with defined exceptions. Do not round a failing value up to pass. This does not certify the rest of the interface.

## Evidence and next research

[S030](../sources/S030.md), [S042](../sources/S042.md). Read each source record for inspection scope and missing details. Source-derived concepts are separated from the suggested application above. No working code has been tested.

## Primary reference checked

[W3C: Understanding SC 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), checked 2026-12-20. The verified scope is the text-contrast threshold and rounding guidance, not the entire reel or a component audit.

## Related

[Base and accent color roles](base-and-accent-palette.md).


## Additional source variation

The usability caption extends the review to every interaction state. Check actual foreground/background pairings in hover, focus, selected, loading and error states. The existing researched scope remains the linked text-contrast standard; this extra reel has not been independently audited.

Evidence: [S090](../sources/S090.md). These observations do not verify code, timing or production behavior.
