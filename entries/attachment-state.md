---
id: "attachment-state"
title: "Attachment status in a composer"
kind: "pattern"
summary: "Keep selected files and their processing state visible before sending."
tags: ["ai", "input", "files", "feedback"]
aliases: []
status: "mapped"
source_ids: ["S088"]
updated: "2026-12-20"
---

# Attachment status in a composer

## Source observation

The overview includes a file-attachment interaction.

## Adaptation and constraints

Show file identity, pending/ready/error state and removal. Do not imply that a file was read merely because it was attached; preserve the draft if processing fails.

The adaptation advice is a handoff for future work, not recovered source code. No working implementation has been tested.

## Evidence

[S088](../sources/S088.md). Read the source records for inspection scope and unfinished extraction.
