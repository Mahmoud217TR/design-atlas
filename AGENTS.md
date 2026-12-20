# Maintaining Design Atlas

## Purpose

Turn links supplied by the owner into reusable interface knowledge. A record represents one concept, not one video. The collection includes motion, UI patterns, design principles, critiques, frameworks and reference tools. These Markdown records are knowledge notes; they are not automatically installed executable agent skills.

## Read efficiently

1. Read the root README catalog first. Select by kind, tags, summary and task constraints.
2. With a checkout, use `python3 scripts/catalog.py search --tag animation --tag navigation` to require both tags. `--any-tag` adds an OR group; `--query` matches words across titles, summaries and aliases. `--format json` is available for tools.
3. Open only selected entry files, then follow related links when needed. Do not concatenate the entire repository into a prompt.
4. Read source notes only when provenance, uncertainty or unfinished extraction matters. A `partial` entry needs more evidence before precise reconstruction.

## Intake whenever the owner supplies a link

Treat a new Instagram reel, video, article, website or library link sent for this collection as an instruction to ingest it. Process each supplied source individually. This is a workflow invoked by incoming requests, not a background watcher.

1. Resolve the current repository and read its latest files before writing. Never replace a newer catalog with an old chat attachment. If only a saved ZIP is available, identify it as a snapshot and resolve the current version before editing it.
2. Normalize source URLs, remove tracking parameters, and check `sources/README.md` for the same source. Keep case-sensitive Instagram shortcodes intact. A new URL is not evidence of a new concept.
3. Inspect the actual source with suitable available tools. For video, distinguish caption, still-frame, partial timeline, and full audiovisual evidence. Never claim to have watched or heard material you did not inspect. Record unavailable information without guessing it.
4. Split the useful material into atomic concepts. Compare the README, metadata aliases, existing behavior and use cases before creating anything. Search semantic synonyms, not only identical titles.
5. Same behavior and purpose: update the existing entry, add the source ID, incorporate new information and variants, and preserve its stable ID. A duplicate with no new information adds provenance only. Different wording or creator does not justify another file. Split only if behavior or application is materially distinct; link related entries.
6. Preserve disagreements as attributed claims. Avoid converting social-media heuristics into universal design rules, accessibility standards, proven implementation facts or reliable AI-authorship detection.
7. References remain `kind: reference`; do not turn an entire component library into an invented technique. Verify its canonical URL, stack, license and availability before recommending adoption. Do not install anything as part of intake.
8. Write original concise explanations with source links. Do not copy captions, transcripts, gated prompts, third-party code or footage wholesale. Do not contact creators, comment for a DM, join waitlists or send messages without explicit authorization.
9. Keep source records and any unresolved extraction in `INBOX.md`. Never create guessed placeholder concepts just to mark a video complete. Each record must say what evidence supports it and what remains unknown.
10. Update `updated` only for meaningful changes. Run `python3 scripts/catalog.py build` and `python3 scripts/catalog.py check`. Review the diff for duplicates, missing links and accidental inclusion of raw source material.
11. Commit and publish through the currently authorized GitHub route. If publishing is blocked, preserve a concrete local/saved result and report the blocker; do not claim remote updates. Report added concepts, enriched concepts, provenance-only duplicates and unresolved sources.

## Editing conventions

- All concepts live in `entries/<stable-kebab-case-id>.md`; kinds and tags carry taxonomy, not folders.
- Metadata is YAML front matter with each value encoded as a JSON string or array. This valid YAML subset needs no third-party parser. Use the template.
- Required keys: `id`, `title`, `kind`, `summary`, `tags`, `aliases`, `status`, `source_ids`, `updated`.
- `mapped`: supported by a caption or clearly observed source, without implementation verification. `partial`: important source information remains unknown. `researched`: primary references have been checked; describe the exact scope. `tested`: accompanying implementation was actually verified. These statuses are not quality scores.
- Source IDs `S001`, `S002`, etc. are stable and never reused. Each `sources/Snnn.md` carries the original URL, creator, inspection level, mapping, gaps and checked date.
- Keep tags lowercase, concrete and reusable. Reuse existing tags first. Aliases carry synonyms such as odometer/rolling counter. Do not use engagement hashtags as taxonomy automatically.
- Keep behavioral notes short. Add research and examples inside the existing file when useful; put substantial demos beside it and link them only on demand.
- Accessibility, reduced motion, keyboard behavior and truthful product claims constrain examples. Decorative effects are optional, not default requirements.
- Use `website-reference` for supplied website inspiration and font specimen pages; WEBSITES.md is generated from that tag. Record page-text observations separately from unverified visual or animation details.
- Use `design-reference` for individual visual studies (such as Dribbble shots); use `dribbble` for that source platform. DESIGNS.md is generated from the reference tag. Keep creator attribution, distinguish curators from original designers, and use the numeric shot ID to deduplicate changing Dribbble URL slugs. A carousel uses one canonical source record; put slide locators in its individual reference notes. Classify each example by its observed purpose rather than repeating the collection caption. Different reference artifacts can share themes without creating duplicate interaction patterns.
- README, WEBSITES.md, DESIGNS.md and `sources/README.md` are generated views. Change metadata/source records, then rebuild. Do not maintain a second JSON database by hand.

## Handoff

An implementing model should state selected entry IDs, translate their behavior into the project's stack, check constraints, and verify interaction states. Source mapping is not proof that code exists or that an experimental CSS feature ships in the target browsers. This file guides agents that read it; a hosted repository alone does not run automations or preserve access across unrelated chats.
