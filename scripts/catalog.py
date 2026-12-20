#!/usr/bin/env python3
"""Build and query the Markdown catalog. Core commands use only the stdlib."""
import argparse
import csv
import io
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit

ROOT = Path(__file__).resolve().parents[1]
KINDS = {"pattern", "principle", "reference", "framework", "checklist"}
STATUSES = {"mapped", "partial", "researched", "tested"}
FIELDS = ("id", "title", "kind", "summary", "tags", "aliases", "status", "source_ids", "updated")


def read_record(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing front matter")
    head, body = text[4:].split("\n---\n", 1)
    metadata = {}
    for line in head.splitlines():
        key, value = line.split(":", 1)
        if key in metadata:
            raise ValueError(f"{path}: duplicate metadata key {key}")
        metadata[key] = json.loads(value.strip())
    return metadata, body


def entries():
    return [read_record(p)[0] for p in sorted((ROOT / "entries").glob("*.md"))]


def sources():
    return [read_record(p)[0] for p in sorted((ROOT / "sources").glob("S[0-9][0-9][0-9].md"))]


def cell(value):
    return str(value).replace("|", "&#124;").replace("\n", " ")


def table(records, prefix=""):
    lines = ["| Entry | Kind | Tags | Summary | Status |", "|---|---|---|---|---|"]
    for e in records:
        target = f"{prefix}entries/{e['id']}.md"
        values = [f"[{e['title']}]({target})", e["kind"], ", ".join(e["tags"]), e["summary"], e["status"]]
        lines.append("| " + " | ".join(cell(v) for v in values) + " |")
    return "\n".join(lines) + "\n"


def rendered_files(records, source_records):
    counts = Counter(e["kind"] for e in records)
    intro = f"""# Design Atlas

A growing collection of reusable interface patterns, design principles and references, organized by concept rather than video.

Start here, select by kind/tags/summary, then read only the matching entry files. For multi-tag filtering with a checkout:

```bash
python3 scripts/catalog.py search --tag animation --tag navigation
python3 scripts/catalog.py search --tag forms --query validation
python3 scripts/catalog.py search --kind reference --format json
```

Repeated `--tag` values require all tags. `--any-tag` adds an OR group; `--exclude-tag`, `--kind`, `--status` and `--limit` narrow results further. `--query` matches all its words across titles, summaries, tags and aliases. No matching entries is a valid result, not a reason to invent a pattern.

[{len(records)} concepts](#catalog), {len(source_records)} unique sources. Kinds: {', '.join(f'{k} ({v})' for k,v in sorted(counts.items()))}. A reference is a research lead, not an installed skill or endorsement.

`mapped` = caption/source concept identified; `partial` = important evidence missing; `researched` = specific primary references checked; `tested` = implementation verified. No complete audiovisual review or working-code test is claimed for this initial intake. Some entire source lists remain unextracted.

[Design references](DESIGNS.md) · [Reference websites](WEBSITES.md) · [Agent intake rules](AGENTS.md) · [Source ledger](sources/README.md) · [Unfinished extraction](INBOX.md) · [Format and token decisions](docs/FORMAT.md) · [Entry template](templates/entry.md)

## Catalog

"""
    source_text = "# Source ledger\n\nOne canonical record per URL. Coverage describes extraction, not implementation quality. All source records disclose their inspection level; do not infer a full video review from a mapped caption.\n\n| Source | Creator | Coverage | Concepts | Original |\n|---|---|---|---|---|\n"
    for s in source_records:
        n = sum(s["id"] in e["source_ids"] for e in records)
        source_text += f"| [{s['id']}: {cell(s['title'])}]({s['id']}.md) | {cell(s['creator'])} | {s['coverage']} | {n} | [Source]({s['url']}) |\n"
    websites = [e for e in records if "website-reference" in e["tags"]]
    source_by_id = {s["id"]: s for s in source_records}
    website_text = "# Reference websites\n\nWebsite inspiration, product examples and type specimens saved by the owner. These are references, not extracted interaction techniques. Read the linked note for evidence and future review prompts.\n\nFilter locally with `python3 scripts/catalog.py search --tag website-reference`. Add another tag, such as `branding` or `typography`, to narrow the results. This index is generated from entry metadata.\n\n| Reference note | Original page | Tags | Focus | Status |\n|---|---|---|---|---|\n"
    for e in websites:
        source = source_by_id[e["source_ids"][0]]
        tags = ", ".join(t for t in e["tags"] if t not in {"resources", "website-reference"})
        values = [f"[{e['title']}](entries/{e['id']}.md)", f"[Visit]({source['url']})", tags, e["summary"], e["status"]]
        website_text += "| " + " | ".join(cell(v) for v in values) + " |\n"
    designs = [e for e in records if "design-reference" in e["tags"]]
    design_text = "# Design references\n\nIndividual design studies saved as references. Creator write-ups or inspected still images establish the cataloged theme; they do not prove working interactions, performance or an implementation stack. A curator is identified explicitly when original authorship is unknown. Follow the source notes for media-review limits.\n\nFilter locally with `python3 scripts/catalog.py search --tag design-reference --tag hero` or add `3d`, `animation`, `ai` or `fintech`. Animation and 3D tags can describe the creator's presentation rather than an inspected live implementation.\n\n| Reference note | Creator / curator | Tags | Focus | Original |\n|---|---|---|---|---|\n"
    for e in designs:
        source = source_by_id[e["source_ids"][0]]
        tags = ", ".join(t for t in e["tags"] if t not in {"resources", "design-reference", "dribbble"})
        values = [f"[{e['title']}](entries/{e['id']}.md)", source["creator"], tags, e["summary"], f"[Source]({source['url']})"]
        design_text += "| " + " | ".join(cell(v) for v in values) + " |\n"
    return {ROOT / "README.md": intro + table(records), ROOT / "sources" / "README.md": source_text, ROOT / "WEBSITES.md": website_text, ROOT / "DESIGNS.md": design_text}


def build():
    records, source_records = entries(), sources()
    for path, content in rendered_files(records, source_records).items():
        path.write_text(content, encoding="utf-8")
    print(f"Built catalog: {len(records)} concepts, {len(source_records)} sources")


def canonical_source_key(url):
    """Deduplicate source identity without lowercasing Instagram shortcodes."""
    parsed = urlsplit(url)
    host = (parsed.hostname or "").casefold().removeprefix("www.")
    if host == "dribbble.com":
        shot = re.match(r"^/shots/(\d+)(?:-|/|$)", parsed.path)
        if shot:
            return f"dribbble.com/shots/{shot.group(1)}"
    if host == "instagram.com":
        post = re.match(r"^/(?:reel|reels|p)/([^/]+)", parsed.path)
        if post:
            return f"instagram.com/post/{post.group(1)}"
    query = [(k, v) for k, v in parse_qsl(parsed.query, keep_blank_values=True)
             if not k.casefold().startswith("utm_") and k.casefold() not in {"fbclid", "igsh"}
             and not (k.casefold() == "ref" and host == "workos.com" and parsed.path.rstrip("/") == "/authkit")]
    suffix = "?" + urlencode(sorted(query)) if query else ""
    return host + (parsed.path.rstrip("/") or "/") + suffix


def check():
    problems = []
    records, source_records = entries(), sources()
    source_ids = {s["id"] for s in source_records}
    for key in ("id", "title"):
        seen = Counter(e[key].casefold() for e in records)
        problems += [f"Duplicate concept {key}: {value}" for value, n in seen.items() if n > 1]
    urls = Counter(canonical_source_key(s["url"]) for s in source_records)
    problems += [f"Duplicate source identity: {url}" for url, n in urls.items() if n > 1]
    if len(source_ids) != len(source_records):
        problems.append("Duplicate source IDs")
    for e in records:
        prefix = e.get("id", "unknown")
        if set(e) != set(FIELDS):
            problems.append(f"{prefix}: incorrect metadata fields")
        if e["kind"] not in KINDS or e["status"] not in STATUSES:
            problems.append(f"{prefix}: unknown kind/status")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", e["id"]):
            problems.append(f"{prefix}: invalid ID")
        for field in ("title", "summary", "updated"):
            if not isinstance(e[field], str) or not e[field].strip():
                problems.append(f"{prefix}: invalid {field}")
        try:
            date.fromisoformat(e["updated"])
        except ValueError:
            problems.append(f"{prefix}: invalid update date")
        for field in ("tags", "aliases", "source_ids"):
            values = e[field]
            if not isinstance(values, list) or not all(isinstance(v, str) and v for v in values):
                problems.append(f"{prefix}: invalid {field}")
            elif len(values) != len(set(values)):
                problems.append(f"{prefix}: repeated {field}")
        if not e["tags"] or any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", t) for t in e["tags"]):
            problems.append(f"{prefix}: invalid tags")
        if not e["source_ids"] or set(e["source_ids"]) - source_ids:
            problems.append(f"{prefix}: missing source")
        if not (ROOT / "entries" / f"{e['id']}.md").is_file():
            problems.append(f"{prefix}: ID/path mismatch")
    for s in source_records:
        if not re.fullmatch(r"S\d{3}", s["id"]) or not (ROOT / "sources" / (s["id"] + ".md")).is_file():
            problems.append(f"{s['id']}: source ID/path mismatch")
    for path in ROOT.rglob("*.md"):
        content = path.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", content):
            if re.match(r"^[a-z][a-z0-9+.-]*:", link) or link.startswith("#"):
                continue
            target = link.split("#", 1)[0]
            resolved = (path.parent / target).resolve()
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                problems.append(f"{path.relative_to(ROOT)}: missing/escaping link {target}")
    for path, expected in rendered_files(records, source_records).items():
        if not path.exists() or path.read_text(encoding="utf-8") != expected:
            problems.append(f"{path.relative_to(ROOT)}: stale generated catalog; run build")
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(f"Valid: {len(records)} concept records, {len(source_records)} unique sources; metadata, local links and generated indexes agree")
    return 0


def search(args):
    result = []
    for e in entries():
        tags = set(e["tags"])
        haystack = " ".join([e["title"], e["summary"], *e["aliases"], *e["tags"]]).casefold()
        if not set(args.tag).issubset(tags):
            continue
        if args.any_tag and not tags.intersection(args.any_tag):
            continue
        if tags.intersection(args.exclude_tag):
            continue
        if args.kind and e["kind"] not in args.kind:
            continue
        if args.status and e["status"] not in args.status:
            continue
        if not all(word.casefold() in haystack for word in args.query.split()):
            continue
        result.append(e)
    if args.limit is not None:
        result = result[:args.limit]
    if args.format == "json":
        selected = [{k: e[k] for k in ("id", "title", "kind", "summary", "tags", "status")} | {"path": f"entries/{e['id']}.md"} for e in result]
        print(json.dumps(selected, ensure_ascii=False, separators=(",", ":")))
    else:
        print(table(result) if result else "No matching entries.", end="\n")


def token_report(args):
    try:
        import tiktoken
    except ImportError:
        raise SystemExit("Optional measurement requires tiktoken. Core build/search/check do not.")
    encoding = tiktoken.get_encoding(args.encoding)
    headers = ["title", "path", "kind", "tags", "summary", "status"]
    values = [[e["title"], f"entries/{e['id']}.md", e["kind"], ", ".join(e["tags"]), e["summary"], e["status"]] for e in entries()]
    md = "| " + " | ".join(headers) + " |\n|" + "|".join("---" for _ in headers) + "|\n"
    md += "".join("| " + " | ".join(cell(v) for v in row) + " |\n" for row in values)
    formats = {"Markdown table": md, "Compact JSON objects": json.dumps([dict(zip(headers, row)) for row in values], ensure_ascii=False, separators=(",", ":")), "Columnar JSON": json.dumps({"columns": headers, "rows": values}, ensure_ascii=False, separators=(",", ":"))}
    for name, delimiter in (("CSV", ","), ("TSV", "\t")):
        buffer = io.StringIO(newline="")
        writer = csv.writer(buffer, delimiter=delimiter, lineterminator="\n")
        writer.writerow(headers)
        writer.writerows(values)
        formats[name] = buffer.getvalue()
    print(f"Tokenizer: {args.encoding}; {len(values)} records; identical field values; serialization only\n")
    print("| Format | Tokens |\n|---|---|")
    for name, content in formats.items():
        print(f"| {name} | {len(encoding.encode(content))} |")


def nonnegative(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("build")
    commands.add_parser("check")
    query = commands.add_parser("search")
    for flag in ("tag", "any-tag", "exclude-tag"):
        query.add_argument("--" + flag, action="append", default=[])
    query.add_argument("--kind", action="append", choices=sorted(KINDS), default=[])
    query.add_argument("--status", action="append", choices=sorted(STATUSES), default=[])
    query.add_argument("--query", default="")
    query.add_argument("--limit", type=nonnegative)
    query.add_argument("--format", choices=("md", "json"), default="md")
    tokens = commands.add_parser("tokens")
    tokens.add_argument("--encoding", default="o200k_base")
    args = parser.parse_args()
    if args.command == "build":
        build()
    elif args.command == "check":
        return check()
    elif args.command == "search":
        search(args)
    else:
        token_report(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
