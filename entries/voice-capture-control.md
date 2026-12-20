---
id: "voice-capture-control"
title: "Voice capture control"
kind: "pattern"
summary: "Make listening, recording and dictation states understandable."
tags: ["voice", "input", "feedback", "animation", "ai"]
aliases: ["voice record", "voice orb", "live dictation"]
status: "mapped"
source_ids: ["S085", "S088"]
updated: "2026-12-20"
---

# Voice capture control

## Source observation

The general overview names voice recording. The AI overview adds an orb-style talk control and waveform dictation.

## Adaptation and constraints

Distinguish idle, listening, processing, stopped and failed states. Reflect actual audio capture, expose stop/cancel and show transcript correction when dictating. The orb and waveform are presentation variants, not proof of recognition quality.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S085](../sources/S085.md), [S088](../sources/S088.md). Read the source records for inspection scope and unfinished extraction.
