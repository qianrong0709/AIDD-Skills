#!/usr/bin/env python3
"""Audit public Crossref paper metadata, separating deposited links and search candidates."""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlencode
from urllib.request import Request, urlopen

BASE = "https://api.crossref.org/works"
RELATIONS = {"is-preprint-of", "has-preprint", "is-version-of", "has-version", "is-variant-form-of"}
DOI = re.compile(r"10\.\d{4,9}/[^\s]+", re.IGNORECASE)


def normalize_doi(raw):
    raw = re.sub(r"^(?:doi:\s*|https?://(?:dx\.)?doi\.org/)", "", raw.strip(), flags=re.I)
    raw = unquote(raw).casefold()
    return raw if DOI.fullmatch(raw) else None


def title_key(title):
    return " ".join(re.findall(r"\w+", unicodedata.normalize("NFKC", title).casefold()))


def label(record, match):
    doi = normalize_doi(str(record.get("DOI", "")))
    names = record.get("title")
    title = names[0] if isinstance(names, list) and names and isinstance(names[0], str) else None
    return {"doi": doi, "title": title, "type": record.get("type"),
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
            if isinstance(link, dict) and link.get("id-type", "").lower() == "doi":
                doi = normalize_doi(str(link.get("id", "")))
                if doi:
                    evidence.add((name, doi))
    return [{"relation": name, "doi": doi, "doi_url": "https://doi.org/" + quote(doi, safe="/"),
             "evidence": "deposited_relation"} for name, doi in sorted(evidence)]


def audit(raw, request_json, rows=5):
    doi = normalize_doi(raw)
    endpoint = BASE + ("/" + quote(doi, safe="/") if doi else
                       "?" + urlencode({"query.title": raw, "rows": rows}))
    out = {"provider": "Crossref", "request": endpoint, "query": raw, "status": "unknown",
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


def load_live(url):
    with urlopen(Request(url, headers={"User-Agent": "AIDD-PaperTracker/0.1", "Accept": "application/json"}),
                 timeout=12) as response:
        payload = response.read(4 * 1024 * 1024 + 1)
        if len(payload) > 4 * 1024 * 1024:
            raise ValueError("Crossref response exceeded 4 MiB")
        return json.loads(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="a public paper title, DOI, or DOI URL")
    parser.add_argument("--fixture", type=Path, help="read a frozen Crossref response without network access")
    parser.add_argument("--rows", type=int, choices=range(1, 11), default=5, metavar="1..10")
    args = parser.parse_args()
    if not args.query.strip() or len(args.query) > 800:
        parser.error("Provide a non-empty query of at most 800 characters.")
    get = load_live if args.fixture is None else lambda _: json.loads(args.fixture.read_text(encoding="utf-8"))
    out = audit(args.query.strip(), get, args.rows)
    out["mode"] = "offline_fixture" if args.fixture else "live"
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 1 if out["status"] in {"provider_unavailable", "invalid_provider_response"} else 0


if __name__ == "__main__":
    sys.exit(main())
