---
id: "website-additions-checklist"
title: "Website additions checklist"
kind: "principle"
summary: "18 verified table-stakes additions agent-built sites omit unless named, mapped to atlas entries."
tags: ["frontend", "quality", "workflow", "ai"]
aliases: ["20 things to add", "claude additions checklist"]
status: "mapped"
source_ids: ["S174"]
updated: "2027-01-01"
---

# Website additions checklist

## What it is

Frame-mapped from @yatesvids, "20 things tell Claude to add" ([S174](../sources/S174.md)); items 19–20 clipped/unverified ("…ble FAQ", "floating contact …") and not guessed. A completeness checklist for agent-built sites — most items are table stakes an agent omits unless named. Mapped against atlas entries; items without an entry are noted as gaps rather than spun into thin concepts.

1. Dark mode toggle — see [Dark-mode surface elevation](dark-surface-elevation.md); respect prefers-color-scheme, persist choice, no flash of wrong theme.
2. Cookie banner — no atlas entry; only where law/analytics actually require consent, with a real reject path, not a dark pattern.
3. Site search — see [Expanding search](expanding-search.md); keyboard shortcut and empty state included.
4. Back-to-top — no entry; show after scroll depth, focus returns to top heading, reduced-motion instant.
5. Mobile menus — see [Pill-to-menu morph](pill-menu-morph.md) and navigation patterns; focus trap and Esc close required.
6. Loading animations — see [Geometry-matched skeleton](geometry-matched-skeleton.md), [Content-first loading](content-first-loading.md).
7. Hover states — every interactive element also needs focus-visible and active states; hover alone excludes touch/keyboard.
8. Scroll progress bars — reading position indicator; decorative, aria-hidden, mirrors origin in RTL.
9. Copy button — with copied confirmation via live region; clipboard API fallback.
10. Print stylesheet — no entry; hide nav/chrome, expand links, black on white; cheap and often forgotten.
11. Sticky headers — see [Sticky-header anchor offset](sticky-anchor-offset.md), [Shrinking headline into header](shrinking-headline-header.md).
12. Skip to content — first focusable element, visible on focus; basic accessibility, non-negotiable.
13. Password visibility toggle — button with aria-pressed/label swap, does not submit the form, keeps value and focus.
14. UTM tracking — only with consent/analytics actually wired; strip parameters from shared URLs where they leak.
15. Form success state — see [Button-to-tick](button-to-tick.md), [Submission pending state](submission-pending-state.md).
16. Form error state — inline messages, aria-describedby, summary for long forms; see [Soft error shake](error-shake.md) as garnish only.
17. Confirmation modals (evident reading) — for destructive/irreversible actions; focus trap, Esc, labelledby; see [Hold to delete](hold-to-delete.md) for the inline alternative.
18. Last updated date — trust signal for content pages; must be truthful, generated from real edit time.
19–20. Unverified in frames — do not guess; see [S174](../sources/S174.md).

## Apply it

Use as a pre-launch sweep on agent-built marketing sites: each item is a yes/no check, not a design decision. Benefit is completeness, not craft — pair with [Unslop](unslop.md) rules for quality and [Impeccable](impeccable.md) for detection. Arabic/RTL: every addition (menus, banners, toggles, progress) must be checked mirrored, with Arabic labels sized and joined correctly.

## Evidence

[S174](../sources/S174.md). Frame-mapped on-screen list; narration not transcribed.
