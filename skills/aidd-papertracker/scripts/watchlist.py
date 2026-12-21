#!/usr/bin/env python3
"""Compare public DOI metadata against a local snapshot; report only new evidence."""
import argparse
import copy
import json
import os
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

from tracker import RELATIONS, audit, load_live, normalize_doi

SCHEMA = 1
MAX_DOIS = 20


def parse_watchlist(text):
    result = []
    for line_no, line in enumerate(text.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        doi = normalize_doi(line)
        if not doi:
            raise ValueError(f"Line {line_no}: expected one public DOI or DOI URL")
        if doi not in result:
            result.append(doi)
    if not 1 <= len(result) <= MAX_DOIS:
        raise ValueError(f"Expected between 1 and {MAX_DOIS} unique DOIs")
    return result


def empty_state():
    return {"schema_version": SCHEMA, "papers": {}}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_state(path):
    try:
        state = read_json(path)
    except FileNotFoundError:
        return empty_state()
    if (not isinstance(state, dict) or type(state.get("schema_version")) is not int or
            state["schema_version"] != SCHEMA or not isinstance(state.get("papers"), dict)):
        raise ValueError("Invalid snapshot; it will not be overwritten")
    for doi, row in state["papers"].items():
        if (doi != normalize_doi(doi) or not isinstance(row, dict) or
                not isinstance(row.get("seen_types"), list) or
                not all(isinstance(t, str) for t in row["seen_types"]) or
                not isinstance(row.get("seen_relations"), list)):
            raise ValueError("Invalid snapshot record; it will not be overwritten")
        for pair in row["seen_relations"]:
            if (not isinstance(pair, list) or len(pair) != 2 or
                    not all(isinstance(v, str) for v in pair) or
                    pair[0] not in RELATIONS or pair[1] != normalize_doi(pair[1])):
                raise ValueError("Invalid snapshot relation; it will not be overwritten")
    return state


def compare(dois, state, lookup):
    papers = copy.deepcopy(state["papers"])
    report = {"changes": [], "baselined": [], "unchanged": [], "unverified": []}
    for doi in dois:
        result = lookup(doi)
        if result["status"] != "exact_doi":
            report["unverified"].append({"doi": doi, "status": result["status"],
                                        "source": result["request"]})
            continue
        record = result["records"][0]
        paper_type = record.get("type")
        relations = {(r["relation"], r["doi"]): r for r in result["relations"] if r["doi"] != doi}
        previous = papers.get(doi)
        old_types = set(previous["seen_types"]) if previous else set()
        old_relations = {tuple(p) for p in previous["seen_relations"]} if previous else set()
        new_relations = sorted(relations.keys() - old_relations)
        journal_type_new = paper_type == "journal-article" and paper_type not in old_types
        # Missing fields or removed metadata are not downgrades. Preserve evidence already seen.
        papers[doi] = {
            **(previous or {}),
            "seen_types": sorted(old_types | ({paper_type} if isinstance(paper_type, str) else set())),
            "seen_relations": [list(p) for p in sorted(old_relations | relations.keys())],
        }
        if previous is None:
            report["baselined"].append(doi)
        elif new_relations or journal_type_new:
            report["changes"].append({"doi": doi, "title": record.get("title"),
                                      "source": result["request"], "new_journal_record_type": journal_type_new,
                                      "new_relations": [relations[p] for p in new_relations]})
        else:
            report["unchanged"].append(doi)
    return report, {**state, "papers": papers}


def save_atomic(path, state):
    if not path.parent.is_dir():
        raise ValueError("Snapshot parent directory does not exist")
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=".papertracker-", delete=False) as f:
            temporary = Path(f.name)
            json.dump(state, f, indent=2, ensure_ascii=False, sort_keys=True)
            f.write("\n")
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--watchlist", required=True, type=Path, help="text file, one public DOI or DOI URL per line")
    parser.add_argument("--state", required=True, type=Path, help="local JSON baseline and seen evidence")
    parser.add_argument("--save", action="store_true", help="update the snapshot after comparing; default is read-only")
    parser.add_argument("--fixture", type=Path, help="offline map of normalized DOIs to Crossref responses")
    args = parser.parse_args()
    try:
        inputs = [args.watchlist] + ([args.fixture] if args.fixture else [])
        if any(args.state.resolve() == path.resolve() for path in inputs):
            raise ValueError("Use a snapshot path separate from the watchlist and fixture")
        dois = parse_watchlist(args.watchlist.read_text(encoding="utf-8"))
        mode = "offline_fixture" if args.fixture else "live"
        state = load_state(args.state)
        if state.get("mode", mode) != mode:
            raise ValueError("Use separate snapshots for live and offline checks")
        state["mode"] = mode
        fixture = read_json(args.fixture) if args.fixture else None
        if args.fixture and not isinstance(fixture, dict):
            raise ValueError("Fixture must be an object mapping DOIs to Crossref responses")
        request_count = 0

        def lookup(doi):
            def request(url):
                nonlocal request_count
                if fixture is not None:
                    if doi not in fixture:
                        raise ValueError("Fixture has no response for this DOI")
                    return fixture[doi]
                if request_count:
                    time.sleep(0.25)
                request_count += 1
                return load_live(url)
            return audit(doi, request)

        report, updated = compare(dois, state, lookup)
        updated["mode"] = mode
        saved = args.save and updated != state
        if saved:
            save_atomic(args.state, updated)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    result = {"provider": "Crossref", "checked_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "mode": mode,
              "checked": len(dois), "status": "partial" if report["unverified"] else "ok",
              "snapshot_saved": saved, **report}
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 1 if report["unverified"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
