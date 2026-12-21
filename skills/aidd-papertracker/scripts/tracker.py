#!/usr/bin/env python3
"""Audit public Crossref paper metadata, separating deposited links and search candidates."""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode

from aidd_sources import CROSSREF as BASE, doi as parse_doi, get as load_live, date_field, clean

RELATIONS = {"is-preprint-of", "has-preprint", "is-version-of", "has-version", "is-variant-form-of"}


def normalize_doi(raw):
    try:
        return parse_doi(raw)
    except ValueError:
        return None


def title_key(title):
    return " ".join(re.findall(r"\w+", unicodedata.normalize("NFKC", title).casefold()))


def label(record, match):
    doi = normalize_doi(str(record.get("DOI", "")))
    names = record.get("title")
    title = names[0] if isinstance(names, list) and names and isinstance(names[0], str) else None
    journal = record.get("container-title") or []
    authors = [clean(a.get("name") or " ".join(filter(None, [a.get("given"), a.get("family")])))
               for a in (record.get("author") or []) if isinstance(a, dict)]
    stamp, stamp_type = date_field(record)
    return {"doi": doi, "title": title, "type": record.get("type"),
            "authors": authors, "venue": journal[0] if isinstance(journal, list) and journal else None,
            "date": stamp or None, "date_field": stamp_type,
            "doi_url": "https://doi.org/" + quote(doi, safe="/") if doi else None,
            "match": match}


def deposited_relations(record):
    relations = record.get("relation", {})
    if not isinstance(relations, dict):
        raise ValueError("Crossref relation field is not an object")
    evidence = set()
    for name in sorted(RELATIONS & relations.keys()):
        links = relations[name]
        if not isinstance(links, list):
            raise ValueError("Crossref relation list is malformed")
        for link in links:
            if not isinstance(link, dict):
                raise ValueError("Malformed Crossref relation")
            if str(link.get("id-type", "")).lower() != "doi":
                continue
            doi = parse_doi(link.get("id"))
            if doi != normalize_doi(record.get("DOI")):
                evidence.add((name, doi))
    return [{"relation": name, "doi": doi, "doi_url": "https://doi.org/" + quote(doi, safe="/"),
             "evidence": "deposited_relation"} for name, doi in sorted(evidence)]


def audit(raw, request_json, rows=5):
    doi = normalize_doi(raw)
    endpoint = BASE + ("/" + quote(doi, safe="/") if doi else
                       "?" + urlencode({"query.title": raw, "rows": rows}))
    out = {"provider": "Crossref", "request": endpoint, "query": doi or raw, "status": "unknown",
           "records": [], "relations": [], "publication_link": "unknown"}
    try:
        payload = request_json(endpoint)
        if not isinstance(payload, dict) or payload.get("status") != "ok":
            raise ValueError("Unexpected Crossref response")
        message = payload.get("message")
        if not isinstance(message, dict):
            raise ValueError("Crossref response has no metadata object")
        if doi:
            row = label(message, "exact_doi")
            if row["doi"] != doi:
                raise ValueError("Crossref record does not match the requested DOI")
            relations = deposited_relations(message)
            out["status"] = "exact_doi"
            out["records"] = [row]
            out["relations"] = relations
            if any(link["relation"] in ("is-preprint-of", "has-preprint") for link in relations):
                out["publication_link"] = "deposited_link_found"
            else:
                out["publication_link"] = "no_supported_link_in_this_record"
        else:
            items = message.get("items")
            if not isinstance(items, list):
                raise ValueError("Crossref response has no title-search result list")
            seen = set()
            for item in items[:rows]:
                if not isinstance(item, dict):
                    continue
                row = label(item, "candidate")
                if not row["doi"] or row["doi"] in seen:
                    continue
                seen.add(row["doi"])
                if row["title"] and title_key(row["title"]) == title_key(raw):
                    row["match"] = "exact_title_text_only"
                out["records"].append(row)
            out["status"] = "title_results" if out["records"] else "no_results_returned"
    except HTTPError as exc:
        out["status"] = "doi_not_found_in_crossref" if doi and exc.code == 404 else "provider_unavailable"
        out["detail"] = f"HTTP {exc.code}"
    except (OSError, URLError, ValueError, TypeError, AttributeError) as exc:
        out["status"] = "provider_unavailable" if isinstance(exc, (OSError, URLError)) else "invalid_provider_response"
        out["detail"] = str(exc)
    return out


def main():
    if len(sys.argv) > 1 and sys.argv[1] in {"discover", "watch", "demo", "diff", "import"}:
        from papers import main as multi_source
        return multi_source()
    parser = argparse.ArgumentParser(description=__doc__,
        epilog="For discovery, snapshots, local diffs and repository updates, use papers.py --help.")
    parser.add_argument("query", help="a public paper title, DOI, or DOI URL")
    parser.add_argument("--fixture", type=Path, help="read a frozen Crossref response without network access")
    parser.add_argument("--rows", type=int, choices=range(1, 11), default=5, metavar="1..10")
    args = parser.parse_args()
    if not args.query.strip() or len(args.query) > 800:
        parser.error("Provide a non-empty query of at most 800 characters.")
    if re.match(r"^(?:https?://|doi:\s*|10\.\d{4,9}/)", args.query.strip(), re.I) and not normalize_doi(args.query):
        parser.error("Malformed DOI or unsupported URL. Use a public DOI, doi.org URL, or title.")
    get = load_live if args.fixture is None else lambda _: json.loads(args.fixture.read_text(encoding="utf-8"))
    out = audit(args.query.strip(), get, args.rows)
    out["mode"] = "offline_fixture" if args.fixture else "live"
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 1 if out["status"] in {"provider_unavailable", "invalid_provider_response"} else 0


if __name__ == "__main__":
    sys.exit(main())
