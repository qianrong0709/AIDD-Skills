"""Find AIDD literature and compare explicitly selected snapshots. Python 3.10+."""
import argparse
import csv
from datetime import date, datetime, timedelta, timezone
import difflib
import io
import json
from pathlib import Path
import re
import sys
import time
from urllib.parse import quote

from aidd_sources import (SCOPE, ERRORS, clean, doi, repo, error_name, pages,
                          find_paper, find_repo)

EXAMPLE = Path(__file__).resolve().parents[1] / "references/example.json"
RELATIONS = ("published", "preprints", "version_of", "versions")


def normalize(value):
    return re.sub(r"[-‐‑–—\s]+", " ", clean(value).casefold()).strip()


def hits(row, topics=()):
    fields = [("title", normalize(row.get("title"))), ("abstract", normalize(row.get("abstract")))]
    fields += [("subject", normalize(s)) for s in row.get("subjects", [])]
    found = {}
    for word in topics or SCOPE["core_keywords"]:
        label = normalize(word)
        if not label:
            continue
        compound = SCOPE["compound_keyword_patterns"].get(label)
        if compound:
            fields2 = fields + [("title + abstract", " ".join(v for _, v in fields[:2]))]
            for place, val in fields2:
                if all(re.search(p, val) for p in compound):
                    found[word] = place
                    break
            continue
        pattern = SCOPE["model_patterns"].get(label, re.escape(label))
        pattern = pattern.replace("optimization", "optimi[sz]ation")
        if label.endswith((" model", "network", "map", "pocket", "site", " pose",
                           " interaction", " prediction", " design")):
            pattern += "s?"
        if label.endswith("affinity"):
            pattern = pattern[:-1] + "(y|ies)"
        for place, val in fields:
            if re.search(r"(?<![a-z0-9])(?:" + pattern + r")(?![a-z0-9])", val):
                found[word] = place
                break
    return found


def version_rank(row):
    version = str(row.get("version") or "").lstrip("vV")
    return (int(version) if version.isdigit() else 0, row.get("date") or "")


def merge(records):
    """One record per DOI. Preserve all explicit relations and evidence locations."""
    by_id = {}
    for raw in records:
        row = dict(raw)
        work = row["doi"] = doi(row.get("doi"))
        if not row.get("title"):
            raise ValueError("Each paper requires a title")
        old = by_id.get(work, {})
        primary, backup = (row, old) if version_rank(row) >= version_rank(old) else (old, row)
        combined = {**backup, **primary}
        # Do not attribute earlier text or screening results to a later revision.
        if backup and version_rank(primary) != version_rank(backup):
            for field in ("abstract", "subjects", "matched", "tier"):
                if field not in primary:
                    combined.pop(field, None)
        for k in RELATIONS:
            values = set()
            for part in (row, old):
                val = part.get(k, [])
                for other in ([val] if isinstance(val, str) else val):
                    values.add(doi(other))
            values.discard(work)
            if values:
                combined[k] = sorted(values)
            else:
                combined.pop(k, None)
        locations = set(old.get("metadata_urls", [])) | set(row.get("metadata_urls", []))
        for doc in (row, old):
            if doc.get("metadata_url"):
                locations.add(doc["metadata_url"])
        combined["metadata_urls"] = sorted(locations)
        provenance = {}
        for part in (old, row):
            for target, refs in part.get("publication_evidence", {}).items():
                target = doi(target)
                if target in combined.get("published", []):
                    provenance.setdefault(target, set()).update(refs)
        combined.pop("publication_evidence", None)
        if provenance:
            combined["publication_evidence"] = {k: sorted(v) for k, v in provenance.items()}
        if not combined.get("abstract") and backup.get("abstract") and version_rank(primary) == version_rank(backup):
            combined["abstract"] = backup["abstract"]
        by_id[work] = combined
    return sorted(by_id.values(), key=lambda x: (x.get("date") or "", x["doi"]), reverse=True)


def tier(row):
    """Keep keyword-only hits visible without presenting them as validated AIDD work."""
    context = normalize(" ".join([row.get("title") or "", row.get("abstract") or "",
                                  *row.get("subjects", [])]))
    compute = re.search(r"\b(?:ai|machine learning|deep learning|docking|diffusion model\w*|"
                        r"molecular dynamics|computational|graph neural|neural network\w*|"
                        r"virtual screening|in silico|qsar|generative|language models?|"
                        r"alphafold\w*|boltz\d*|proteinmpnn|rfdiffusion\w*|aidd)\b", context)
    biology = re.search(r"\b(?:drugs?|ligands?|binders?|peptides?|proteins?|"
                        r"antibod(?:y|ies)|therapeutic\w*|inhibitors?|pharmac\w*|"
                        r"admet|qsar|docking|aidd|affinity|bioactiv\w*)\b", context)
    return "focus" if compute and biology else "review"


def shortlist(rows, topics=()):
    results = []
    for row in merge(rows):
        if clean(row["title"]).lower().startswith(tuple(SCOPE["excluded_title_prefixes"])):
            continue
        evidence = hits(row, topics)
        if evidence:
            results.append({**row, "matched": evidence, "tier": tier(row)})
    return sorted(results, key=lambda r: r["tier"] != "focus")


def snapshot():
    return {"schema": 1, "checked_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "papers": [], "repositories": [], "warnings": [], "coverage": {}}


def discover(start, end, sources, cap, topics):
    out = snapshot()
    out.update({"window": [start, end], "topics": topics or ["AIDD scope"],
                "date_basis": "Crossref pub-date or bioRxiv posted date"})
    gathered = []
    for source in dict.fromkeys(sources):
        info = {"read": 0, "skipped": 0, "pages": 0, "complete": False}
        out["coverage"][source] = info
        seen = set()
        try:
            for rows, bad, last in pages(source, start, end, cap):
                token = tuple((r["doi"], r.get("version")) for r in rows)
                if token and token in seen:
                    raise ValueError("Repeated page")
                seen.add(token)
                info["read"] += len(rows)
                info["skipped"] += bad
                info["pages"] += 1
                gathered.extend(rows)
                info["complete"] = last and not info["skipped"]
            if not info["complete"]:
                out["warnings"].append(f"{source}: partial coverage, check page limit and skipped items")
        except ERRORS as exc:
            out["warnings"].append(f"{source}: incomplete ({error_name(exc)})")
    out["papers"] = shortlist(gathered, topics)
    return out


def watch(dois, repos, follow):
    out = snapshot()
    original = list(dict.fromkeys(doi(value) for value in dois))
    projects = list(dict.fromkeys(repo(value) for value in repos))
    todo = list(original)
    for number, work in enumerate(todo):
        if number:
            time.sleep(1.05)
        records, issues = find_paper(work)
        out["papers"].extend(records)
        out["warnings"].extend(issues)
        if follow and work in original:
            for item in records:
                for linked in item.get("published", []):
                    if linked not in todo:
                        todo.append(linked)
    out["papers"] = merge(out["papers"])
    for name in projects:
        try:
            info, issues = find_repo(name)
            out["repositories"].append(info)
            out["warnings"].extend(issues)
        except ERRORS as exc:
            out["warnings"].append(f"GitHub {name}: unavailable ({error_name(exc)})")
    return out


def linked_records(rows):
    """Group returned DOIs connected by explicit version or publication links."""
    links = {row["doi"]: set() for row in rows}
    for row in rows:
        current = row["doi"]
        for field in RELATIONS:
            for target in row.get(field, []):
                if target in links and target != current:
                    links[current].add(target)
                    links[target].add(current)
    groups, seen = [], set()
    for start in sorted(links):
        if start in seen or not links[start]:
            continue
        group, pending = set(), [start]
        while pending:
            node = pending.pop()
            if node in group:
                continue
            group.add(node)
            pending.extend(links[node] - group)
        groups.append(sorted(group))
        seen.update(group)
    return groups


def changes(old, new):
    events = []
    for group, field, attrs in (
            ("papers", "doi", ("version", "title", "date", "type", *RELATIONS, "notices")),
            ("repositories", "repo", ("canonical", "release", "prerelease", "assets", "last_push", "archived"))):
        previous = {r[field]: r for r in old[group]}
        for item in new[group]:
            ident = item[field]
            if ident not in previous:
                events.append({"id": ident, "field": "first observed", "before": None, "after": ident})
                continue
            before = previous[ident]
            for attr in attrs:
                if attr not in item or before.get(attr) == item[attr]:
                    continue
                if attr in RELATIONS:
                    added = sorted(set(item[attr]) - set(before.get(attr, [])))
                    if not added:
                        continue
                if attr in ("version", "date", "last_push", "release") and not item[attr]:
                    continue
                events.append({"id": ident, "field": attr, "before": before.get(attr), "after": item[attr]})
    return events


def read_snapshot(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if type(data.get("schema")) is not int or data["schema"] != 1 or not isinstance(data.get("papers"), list):
        raise ValueError("Use snapshot schema 1 with a papers list")
    data["papers"] = merge(data["papers"])
    data["repositories"] = [{**r, "repo": repo(r["repo"])} for r in data.get("repositories", [])]
    return data


def diff_text(paths, limit):
    texts = [p.read_text(encoding="utf-8").splitlines() for p in paths]
    lines = list(difflib.unified_diff(*texts, fromfile="earlier", tofile="later", n=2, lineterm=""))
    print("\n".join(lines[:limit]) if lines else "No line differences.")
    if len(lines) > limit:
        print(f"Partial diff: {len(lines) - limit} more lines. Increase --limit.")
    return 0


def md(text):
    return re.sub(r"([\\\[\]()|*_])", r"\\\1", clean(text)).replace("!", r"\!")


def link(work):
    return "https://doi.org/" + quote(work, safe="/")


def pretty(value):
    if value is None or value == []:
        return "—"
    if isinstance(value, list):
        return ", ".join(md(str(v)) for v in value)
    return md(str(value))


def render(data):
    lines = ["# AIDD PaperTracker", ""]
    if data.get("demo"):
        lines.extend(["**Synthetic offline example. No live publication or code claims.**", ""])
    if data.get("checked_at"):
        lines += ["Snapshot " + md(data["checked_at"]), ""]
    if "window" in data:
        lines.append(" – ".join(data["window"]) + " · " + data["date_basis"])
    for source, info in data.get("coverage", {}).items():
        status = "complete" if info["complete"] else "partial"
        lines.append(f"- {source} · {info['read']} records · {info['skipped']} skipped · {status}")
    for note in data.get("warnings", []):
        lines.append("- **Check coverage** · " + md(note))
    if "review_count" in data:
        lines.append(f"- {data['review_count']} keyword matches set aside by the focus heuristic")
    if "changes" in data:
        lines += ["", "## Changes observed", ""]
        for event in data["changes"]:
            lines.append("- {} · {} · {} → {}".format(
                *[pretty(event[k]) for k in ("id", "field", "before", "after")]))
        if not data["changes"]:
            lines.append("No differences in the observed fields. Check coverage before drawing conclusions.")
    if data.get("linked_records"):
        lines += ["", "## Linked DOI records", "",
                  "These records share explicit publication or version links. Review them together.", ""]
        for group in data["linked_records"]:
            lines.append("- " + " · ".join(md(v) for v in group))
    lines += ["", f"## DOI records ({len(data['papers'])})", ""]
    for item in data["papers"]:
        work = item["doi"]
        title = md(item["title"])
        lines += [f"### {title}" if data.get("demo") else f"### [{title}]({link(work)})", ""]
        lines.append(" · ".join(md(x) for x in (item.get("source"), item.get("date"),
                     ("v" + str(item["version"])) if item.get("version") else "", work) if x))
        if len(item.get("published", [])) > 1:
            lines += ["", "Multiple journal links. Check for version-specific DOIs before counting studies."]
        if item.get("tier"):
            lines += ["", "Triage · " + md(item["tier"])]
        if item.get("matched"):
            lines += ["", "Matched " + ", ".join(md(k) + " (" + md(v) + ")" for k, v in item["matched"].items())]
        for field in RELATIONS:
            if item.get(field):
                entries = [value if data.get("demo") else f"[{md(value)}]({link(value)})" for value in item[field]]
                lines += ["", field.replace("_", " ").capitalize() + " · " + ", ".join(entries)]
        if not item.get("published") and item.get("type") == "posted-content":
            lines += ["", "Publication link unverified."]
        if item.get("notices"):
            lines += ["", "Check notices in source metadata before citing."]
        lines.append("")
    if data["repositories"]:
        lines += ["## GitHub", ""]
    for item in data["repositories"]:
        name = item["repo"]
        ref = md(name) if data.get("demo") else f"[{md(name)}](https://github.com/{name})"
        tag = item.get("release", "unverified") or "none observed"
        lines.append(f"- {ref} · release {md(tag)} · push {md(item.get('last_push') or 'unknown')}")
        if item.get("prerelease"):
            lines.append("  - Prerelease")
        if item.get("assets"):
            lines.append("  - Attached files · " + ", ".join(md(a) for a in item["assets"]))
    return "\n".join(lines)


def export_csv(data):
    stream = io.StringIO()
    csvout = csv.writer(stream)
    csvout.writerow(["title", "doi", "source", "date", "version", "published_dois", "matched", "tier", "coverage_warnings"])
    for row in data["papers"]:
        vals = [row.get(f, "") for f in ("title", "doi", "source", "date", "version")]
        vals.extend(["; ".join(row.get("published", [])), "; ".join(row.get("matched", {})), row.get("tier", ""),
                     "; ".join(data.get("warnings", []))])
        csvout.writerow([("'" if str(v).lstrip().startswith(("=", "+", "-", "@")) else "") + str(v)
                         for v in vals])
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="command", required=True)
    output = argparse.ArgumentParser(add_help=False)
    output.add_argument("--format", choices=["md", "json", "csv"], default="md")
    output.add_argument("--save", type=Path, help="Create a new JSON snapshot without overwriting")
    output.add_argument("--previous", type=Path, help="Earlier snapshot for comparison only")
    output.add_argument("--focused", action="store_true", help="Keep screened hits with computing and biomedical cues")
    actions.add_parser("demo", parents=[output], help="Show synthetic changes offline")
    batch = actions.add_parser("import", parents=[output], help="Read a normalized JSON snapshot offline")
    batch.add_argument("path", type=Path)
    batch.add_argument("--screen", action="store_true", help="Apply the AIDD scope rules")
    batch.add_argument("--topic", action="append", default=[], help="Replace scope with a term, repeatable")
    recent = actions.add_parser("discover", parents=[output], help="Search public journal and preprint APIs")
    recent.add_argument("--days", type=int, default=7)
    recent.add_argument("--until", type=date.fromisoformat, help="Inclusive YYYY-MM-DD, defaults to Shanghai today")
    recent.add_argument("--topic", action="append", default=[], help="Use custom terms instead of scope, OR")
    recent.add_argument("--source", action="append", choices=["journals", "chemrxiv", "biorxiv"])
    recent.add_argument("--max-pages", type=int, default=100, help="Upper bound per source group")
    lookup = actions.add_parser("watch", parents=[output], help="Check explicit DOI and GitHub identifiers once")
    lookup.add_argument("--doi", action="append", default=[])
    lookup.add_argument("--repo", action="append", default=[])
    lookup.add_argument("--follow", action="store_true", help="Check linked journal DOI metadata one hop")
    diff = actions.add_parser("diff", help="Compare local UTF-8 article text with line numbers")
    diff.add_argument("paths", type=Path, nargs=2)
    diff.add_argument("--limit", type=int, default=200)
    args = parser.parse_args()
    try:
        if any(not normalize(topic) for topic in getattr(args, "topic", [])):
            parser.error("Use a non-empty topic")
        if args.command == "diff":
            if args.limit < 1:
                parser.error("Use a positive line limit")
            return diff_text(args.paths, args.limit)
        old = read_snapshot(args.previous) if args.previous else None
        if args.command == "demo":
            if args.previous:
                parser.error("Demo uses its own prior snapshot")
            sample = json.loads(EXAMPLE.read_text(encoding="utf-8"))
            old, out = sample["before"], sample["after"]
            out["papers"] = shortlist(out["papers"])
        elif args.command == "import":
            out = read_snapshot(args.path)
            out.pop("changes", None)
            if args.screen or args.topic:
                out["papers"] = shortlist(out["papers"], args.topic)
        elif args.command == "discover":
            if not 1 <= args.days <= 366 or not 1 <= args.max_pages <= 1000:
                parser.error("Use 1–366 days and 1–1000 pages per source")
            until = args.until or datetime.now(timezone(timedelta(hours=8))).date()
            start = until - timedelta(days=args.days - 1)
            out = discover(start.isoformat(), until.isoformat(),
                           args.source or ["journals", "chemrxiv", "biorxiv"], args.max_pages, args.topic)
        else:
            if args.focused:
                parser.error("--focused requires a screening step")
            if not args.doi and not args.repo:
                parser.error("Explicitly supply at least one public --doi or --repo")
            if args.format == "csv" and not args.doi:
                parser.error("CSV only contains papers. Use md or json to see repositories.")
            out = watch(args.doi, args.repo, args.follow)
        if args.focused:
            if args.command == "watch" or (args.command == "import" and not (args.screen or args.topic)):
                parser.error("--focused requires a screening step")
            out["review_count"] = sum(r["tier"] == "review" for r in out["papers"])
            out["papers"] = [r for r in out["papers"] if r["tier"] == "focus"]
        if old:
            if bool(old.get("demo")) != bool(out.get("demo")):
                parser.error("Separate synthetic snapshots from real records")
            out["changes"] = changes(old, out)
        out["linked_records"] = linked_records(out["papers"])
        raw = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
        if args.save:
            with args.save.open("x", encoding="utf-8") as stream:
                stream.write(raw)
        if args.format == "csv":
            sys.stdout.write(export_csv(out))
        elif args.format == "json":
            sys.stdout.write(raw)
        else:
            print(render(out))
        if out.get("warnings"):
            print("Partial coverage. Inspect warnings in the JSON report.", file=sys.stderr)
            return 2
        return 0
    except (ValueError, TypeError, AttributeError, KeyError, OSError, OverflowError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
