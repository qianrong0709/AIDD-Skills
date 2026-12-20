---
name: aidd-papertracker
description: Look up publicly disclosed research papers by DOI or title and audit Crossref preprint-to-publication or version relationships. Use for publication-status checks, local DOI watchlists, or source-linked change reports, not continuous monitoring or experimental design.
---

# AIDD-PaperTracker

Run the read-only tracker from this skill folder:

```sh
python3 scripts/tracker.py '<public paper DOI or title>'
python3 scripts/tracker.py 10.5555/aidd-demo-preprint --fixture references/crossref-demo.json
```

The second example uses fictional metadata. Live mode sends the query to Crossref; do not submit private working titles or unpublished text. No account, paid API key, or Notion access is required.

1. Prefer a DOI. A title search produces candidates, even when the text matches exactly. Verify DOI, authors, and venue before identifying a work; then rerun using its DOI.
2. Report the relationship direction and link both DOIs. Distinguish a deposited **preprint-to-publication relation** (`is-preprint-of` or `has-preprint`) from version or variant relations. A deposited link is evidence of an association; inspect the landing page before labeling the target an accepted manuscript or journal version of record.
3. Keep Crossref errors, missing records, and absent relationship fields distinct. No deposited link in one record does not establish that the work is unpublished. If needed, verify the journal or preprint landing page separately and cite the direct source.
4. Treat code, data, and weights as separate claims. Check a paper's availability statement and the destination before citing a release; the CLI does not find or verify these artifacts. This skill does not schedule checks or write to any account.

## Check a DOI watchlist

For repeated checks, use [the watchlist workflow](references/watchlist.md). With an explicit list of public DOIs and a local snapshot, report newly observed deposited links only. The first successful lookup per DOI establishes the baseline rather than alerting on old metadata. Preview is read-only by default. Only use `--save` when the user wants to establish or refresh their saved snapshot, and keep unavailable checks separate from changes.

Sources: [Crossref REST API](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) and [preprint relationship guidance](https://support.crossref.org/hc/en-us/articles/213126346-Posted-content-includes-preprints). For broad feed discovery, the separate [Notion paper digest](https://github.com/qianrong0709/notion-arxiv-digest) can be used independently.
