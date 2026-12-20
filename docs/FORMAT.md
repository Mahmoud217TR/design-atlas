# Format and retrieval decisions

## Decision

Use a compact Markdown table in the root README for browsing, one Markdown file per concept for detail, and a short AGENTS.md for intake and retrieval rules. Metadata inside each record is the single source of truth. A dependency-free Python script generates the catalog and supports exact tag filtering before any record bodies enter a model's context.

JSON is useful as a machine output (`search --format json`). A permanent hand-maintained JSON index would duplicate metadata and invite drift. The front matter uses JSON-encoded values in YAML syntax so Python's standard JSON parser can read individual values reliably, including commas and colons in strings.

## Token cost

There is no universally smallest format for every dataset and tokenizer. For uniform rows, shared table headers avoid JSON's repeated object keys. A flat TSV can be smaller still, but a Markdown table adds readable links and renders directly on GitHub. Retrieval scope usually matters more than a few delimiter tokens: a model should receive a small selected set rather than all note bodies.

The optional `python3 scripts/catalog.py tokens` command measures this collection's same metadata in Markdown, compact JSON objects, columnar JSON, CSV and TSV using the installed `tiktoken` package. It reports its tokenizer, includes identical field values in every format, and compares data serialization only. Do not describe bytes or character counts as tokens, or generalize a tokenizer result to all models. The core collection has no package dependency.

Initial snapshot measurement, 2026-12-20, `o200k_base`, 134 records, identical title/path/kind/tags/summary/status values:

| Format | Tokens |
|---|---|
| Markdown table | 4,265 |
| Compact JSON objects | 5,617 |
| Columnar JSON | 4,159 |
| CSV | 4,016 |
| TSV | 4,125 |

The table used about 24% fewer tokens than JSON objects. CSV was the smallest measured representation; columnar JSON also avoided repeated keys. Markdown was chosen for direct GitHub browsing at modest overhead. This comparison excludes record bodies and the README introduction; it measures size, not retrieval accuracy.

## Research consulted, 2026-12-20

- [AGENTS.md](https://agents.md/): a predictable agent-instruction file supported by several coding agents. This does not guarantee every model loads it automatically.
- [Effective context engineering for AI agents, Anthropic](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents): select a small useful context and retrieve details as needed. This informed progressive disclosure; it is not evidence that one serialization always wins.
- [Token-format comparison, original benchmark repository](https://github.com/vladyslav-panchenko280/llm-token-compare): an example where Markdown tables used fewer tokens than compact JSON objects, while TSV used fewer still. Its corpus and tokenizer differ from this collection; use the local measurement for this snapshot.

## Growth

Start with one catalog while it is inexpensive to scan. If it becomes unwieldy, generate per-topic subindexes from the same metadata and leave a brief root router. Do not add a vector database, MCP server or build system until collection size or actual retrieval failures justify it. Source records remain separate from the catalog so incomplete videos do not inflate everyday context.

## Repository

Canonical repository: [Mahmoud217TR/design-atlas](https://github.com/Mahmoud217TR/design-atlas), created by the owner. Clone the current repository and follow AGENTS.md for intake. Earlier ZIP exports are snapshots, not the current source of truth.

No license for third-party videos or code is granted by this collection; original notes link back to their sources. A license for the owner's original notes remains an owner decision.
