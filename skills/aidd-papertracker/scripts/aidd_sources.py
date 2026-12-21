"""Read-only clients for public metadata. All outbound destinations are fixed."""
import html
import json
from pathlib import Path
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlencode, urlparse, urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request

SCOPE = json.loads((Path(__file__).resolve().parents[1] / "references/scope.json").read_text(encoding="utf8"))
CROSSREF = "https://api.crossref.org/works"
BIO = "https://api.biorxiv.org/details/biorxiv/"
GH = "https://api.github.com/repos/"
HOSTS = {"api.crossref.org", "api.biorxiv.org", "api.github.com"}


def clean(text):
    return " ".join(re.sub(r"<[^>]*>", " ", html.unescape(str(text or ""))).split())


def doi(value):
    """Canonical public DOI for lookups, snapshots and deposited relations."""
    raw = re.sub(r"^doi:\s*", "", str(value or "").strip(), flags=re.I)
    if re.match(r"^https?://(?:dx\.)?doi\.org/", raw, re.I):
        raw = urlsplit(raw).path.lstrip("/")
    raw = unquote(raw, errors="strict").casefold()
    if (not re.fullmatch(r"10\.\d{4,9}/[^\s?#\x00-\x1f\x7f]+", raw)
            or any(p in (".", "..") for p in raw.split("/"))):
        raise ValueError("Expected a DOI or a doi.org URL")
    return raw


def repo(value):
    name = re.sub(r"^https://github\.com/", "", str(value).strip(), flags=re.I).rstrip("/")
    if not re.fullmatch(r"[a-zA-Z0-9-]+/[A-Za-z0-9_.-]+", name) or name.split("/")[1] in (".", ".."):
        raise ValueError("Expected a public GitHub owner/repository")
    return name.lower()


def valid_url(url):
    parts = urlparse(url)
    if parts.scheme != "https" or parts.netloc not in HOSTS:
        raise ValueError("Unexpected API host")
    return url


class Redirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return super().redirect_request(req, fp, code, msg, headers, valid_url(newurl))


def get(url):
    request = Request(valid_url(url), headers={
        "User-Agent": "AIDD-PaperTracker (https://github.com/qianrong0709/AIDD-Skills)",
        "Accept": "application/json",
    })
    for attempt in range(3):
        try:
            with build_opener(Redirects).open(request, timeout=18) as response:
                raw = response.read(16_000_001)
            if len(raw) > 16_000_000:
                raise ValueError("API response exceeded the local size limit")
            return json.loads(raw)
        except HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 2:
                raise
            delay = error.headers.get("Retry-After", "")
            if delay.isdigit() and int(delay) > 15:
                raise
            time.sleep(int(delay) if delay.isdigit() else 2 ** (attempt + 1))


def first(items):
    return items[0] if isinstance(items, list) and items else ""


def date_field(item):
    for field in ("published-online", "published", "issued", "published-print"):
        parts = first((item.get(field) or {}).get("date-parts", []))
        if parts and parts[0]:
            return "-".join(f"{v:02d}" for v in parts), field
    return "", "unknown"


def crossref(item):
    stamp, kind = date_field(item)
    work = doi(item["DOI"])
    journal = clean(first(item.get("container-title")))
    if work.startswith("10.26434/") and item.get("type") == "posted-content":
        journal = "ChemRxiv"
    paper = {"doi": work, "title": clean(first(item.get("title"))),
             "date": stamp, "date_field": kind, "source": journal or "Crossref",
             "type": item.get("type", "unknown"), "abstract": clean(item.get("abstract")),
             "subjects": [clean(s) for s in item.get("subject", [])],
             "metadata_url": CROSSREF + "/" + quote(work, safe="/")}
    fields = {"is-preprint-of": "published", "has-preprint": "preprints",
              "is-version-of": "version_of", "has-version": "versions"}
    for rel, key in fields.items():
        for obj in (item.get("relation") or {}).get(rel, []):
            if str(obj.get("id-type", "doi")).lower() != "doi":
                continue
            try:
                related = doi(obj.get("id"))
            except ValueError:
                continue
            if related != work:
                paper.setdefault(key, []).append(related)
    if item.get("update-to"):
        paper["notices"] = [{"type": x.get("type"), "doi": x.get("DOI")} for x in item["update-to"]]
    if item.get("author"):
        paper["authors"] = [clean(" ".join(filter(None, (a.get("given"), a.get("family"), a.get("name")))))
                            for a in item["author"]]
    if not paper["title"]:
        paper["title"] = work
    if paper.get("published"):
        paper["publication_evidence"] = {d: [paper["metadata_url"]] for d in paper["published"]}
    return paper


def biorxiv(item):
    work = doi(item["doi"])
    paper = {"doi": work, "title": clean(item["title"]), "type": "posted-content",
             "source": "bioRxiv", "date": item.get("date", ""), "date_field": "posted",
             "version": str(item.get("version") or ""), "abstract": clean(item.get("abstract")),
             "subjects": [clean(item.get("category"))],
             "metadata_url": BIO + quote(work, safe="/") + "/na/json"}
    if item.get("authors"):
        paper["authors"] = [clean(a) for a in item["authors"].split(";") if clean(a)]
    if str(item.get("published", "")).lower().strip() not in ("", "na", "n/a", "none", "null"):
        linked = doi(item["published"])
        if linked != work:
            paper["published"] = [linked]
            paper["publication_evidence"] = {linked: [paper["metadata_url"]]}
    return paper


def bio_page(result):
    info = first(result.get("messages"))
    if not isinstance(info, dict) or info.get("status") != "ok":
        raise ValueError("bioRxiv returned an unconfirmed response")
    return result["collection"], int(info["total"]) if "total" in info else None


def pages(source, start, end, cap=10, fetch=get):
    """Yield a page and whether it is the last. Limits are per source group."""
    cursor = "*"
    offset = 0
    for index in range(cap):
        if source == "biorxiv":
            batch, total = bio_page(fetch(f"{BIO}{start}/{end}/{offset}/json"))
            offset += len(batch)
            last = offset >= total if total is not None else not batch
            if not batch and not last:
                raise ValueError("bioRxiv returned an empty intermediate page")
            parse = biorxiv
        else:
            if source == "journals":
                filters = ["type:journal-article"] + [
                    "issn:" + issn for codes in SCOPE["journals"].values() for issn in codes]
            elif source == "chemrxiv":
                filters = ["type:posted-content", "prefix:10.26434"]
            else:
                raise ValueError("Unknown source")
            filters.extend([f"from-pub-date:{start}", f"until-pub-date:{end}"])
            params = {"filter": ",".join(filters), "rows": 200, "cursor": cursor,
                      "select": "DOI,title,container-title,type,abstract,author,published-online,published-print,published,issued,subject,relation"}
            response = fetch(CROSSREF + "?" + urlencode(params))["message"]
            batch = response["items"]
            cursor = response.get("next-cursor")
            offset += len(batch)
            total = response.get("total-results")
            last = offset >= int(total) if total is not None else len(batch) < 200
            if not batch and not last:
                raise ValueError("Empty intermediate Crossref page")
            if not last and not cursor:
                raise ValueError("Crossref cursor missing")
            parse = crossref
        rows, bad = [], 0
        for entry in batch:
            try:
                rows.append(parse(entry))
            except (TypeError, KeyError, ValueError, AttributeError):
                bad += 1
        yield rows, bad, last
        if last:
            break
        if index + 1 < cap:
            time.sleep(1.05)


ERRORS = (OSError, ValueError, TypeError, KeyError, AttributeError, URLError)


def error_name(error):
    if isinstance(error, HTTPError):
        return f"HTTP {error.code}"
    return type(error).__name__


def find_paper(work, fetch=get):
    work = doi(work)
    result, warnings = [], []
    try:
        row = crossref(fetch(CROSSREF + "/" + quote(work, safe="/"))["message"])
        if row["doi"] != work:
            raise ValueError("Unexpected DOI in response")
        result.append(row)
    except ERRORS as exc:
        warnings.append(f"Crossref {work}: {error_name(exc)}")
    if work.startswith(("10.1101/", "10.64898/")):
        try:
            entries, _ = bio_page(fetch(BIO + quote(work, safe="/") + "/na/json"))
            matching = [biorxiv(r) for r in entries if doi(r["doi"]) == work]
            if not matching:
                raise ValueError("No corresponding bioRxiv metadata")
            result.extend(matching)
        except ERRORS as exc:
            warnings.append(f"bioRxiv {work}: {error_name(exc)}")
    return result, warnings


def find_repo(name, fetch=get):
    name = repo(name)
    base = GH + name
    item = fetch(base)
    if item.get("private") is not False:
        raise ValueError("Unconfirmed public repository")
    record = {"repo": name, "canonical": repo(item["full_name"]), "archived": item["archived"],
              "last_push": item.get("pushed_at")}
    warnings = []
    try:
        releases = fetch(base + "/releases?per_page=1")
        if not isinstance(releases, list):
            raise ValueError("Invalid GitHub release list")
        record["release"] = releases[0]["tag_name"] if releases else None
        record["prerelease"] = bool(releases and releases[0].get("prerelease"))
        record["assets"] = sorted(a["name"] for a in releases[0].get("assets", [])) if releases else []
    except ERRORS as exc:
        warnings.append(f"GitHub releases {name}: {error_name(exc)}")
    return record, warnings
