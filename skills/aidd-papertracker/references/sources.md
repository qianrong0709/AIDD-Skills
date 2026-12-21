# Sources and interpretation

## Discovery

- [Crossref filters](https://www.crossref.org/documentation/retrieve-metadata/rest-api/rest-api-filters/) cover journal ISSNs and the posted-content prefix 10.26434 for ChemRxiv. The window uses publication dates, which may differ from registration dates in the original digest. Preserve incomplete dates such as a year alone. Verify exact first-online dates on the publisher page. Some records lack an abstract.
- The [bioRxiv API](https://api.biorxiv.org/) supplies posted dates, versions and publication links. Its version history may be incomplete. The watcher checks bioRxiv for prefixes 10.1101 and 10.64898 alongside Crossref. The prefixes are not exclusive to bioRxiv.
- Use inclusive calendar days ending today in Shanghai, or set `--until YYYY-MM-DD`. Repeat `--source journals`, `--source chemrxiv` or `--source biorxiv` to narrow the scope. Long searches may take minutes. Each group has a 100-page safety limit, adjustable with `--max-pages`. On an incomplete result, inspect warnings and narrow the window. Complete pagination only describes the selected provider query.
- Screened matches include hit locations. The optional `--focused` filter requires both a computational and a biomedical cue. It can miss relevant items. Review excluded hits using the full snapshot. Routine discovery excludes correction and retraction titles matching the source rules. Check publisher notices separately before relying on a result.

## Tracking

- [Crossref relationships](https://www.crossref.org/documentation/schema-library/markup-guide-metadata-segments/relationships/) and the bioRxiv published field supply direct links. Inspect `publication_evidence` to see which provider reported which DOI. One preprint may have multiple publication identifiers. Distinct DOI records are preserved, including version-specific identifiers. Recheck prior and current versions when a provider reports a change.
- `--follow` retrieves available journal DOI records one hop from the explicit watch list. This does not imply acceptance, experimental replication, full text access or complete coverage. Use the bare DOI, without a bioRxiv URL version suffix. Preserve DOI-internal ChemRxiv version suffixes.
- [GitHub metadata](https://docs.github.com/en/rest/repos/repos) and the [first public release returned by GitHub](https://docs.github.com/en/rest/releases/releases) provide last push time, archive status, release tag and attachments. Prereleases may appear. Unauthenticated access is rate-limited. Supply only public project names.
- Missing observations are not interpreted as deletions. Reuse the same query with `--previous` to compare snapshots. Query identifiers are never read automatically from older files. Inspect reported provider errors before interpreting a difference. External lookups send public DOI / repository identifiers or date and source filters to the relevant provider. Topic screening happens locally.

## Local input and output

Use a UTF-8 object matching one of the snapshots inside [example.json](example.json). Import the snapshot object directly, not its outer before/after wrapper. Minimal example with fictional metadata:

```json
{
  "schema": 1,
  "papers": [{"doi":"10.0000/demo","title":"Example only","source":"Example","date":"2026-01-05"}],
  "repositories": []
}
```

Optional paper fields include `type`, `version`, `abstract`, `subjects` (list), and `published` (list of verified journal DOIs). Do not add a speculative match to that field. Label the provenance of imported metadata. Use `--screen` to filter imported results. Plain import preserves all records and performs DOI deduplication. For local text comparisons, preserve table labels and line breaks during extraction. Diff output is capped at 200 lines unless `--limit` is supplied.

Markdown is the default. JSON includes coverage, version links and repository fields. CSV includes paper rows only. A new `--save` path always stores JSON independently of the display format. An existing path is never overwritten.
