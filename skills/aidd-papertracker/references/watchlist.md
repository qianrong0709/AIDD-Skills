# DOI watchlists and change reports

From the `skills/aidd-papertracker` folder, put between 1 and 20 **public** DOIs in a text file, one per line. Blank lines and lines starting with `#` are ignored. The parser accepts DOI URLs and collapses duplicates. Save the watchlist and snapshot outside the public repository.

```sh
# First run: save the initial state, without reporting old results as new.
python3 scripts/watchlist.py --watchlist ~/papers.txt --state ~/papertracker-state.json --save

# Later: preview changes without modifying the saved snapshot.
python3 scripts/watchlist.py --watchlist ~/papers.txt --state ~/papertracker-state.json

# After reviewing the report: recheck and update the snapshot.
python3 scripts/watchlist.py --watchlist ~/papers.txt --state ~/papertracker-state.json --save
```

Use one process per snapshot. `changes` contains newly observed deposited links or a newly observed journal-article record type. It is a change in **Crossref evidence**, not a claim that the article itself was published since the last run. Publication and other version relations are labeled separately. The official landing pages may contain links absent from Crossref. Use [the separate multi-source commands](../SKILL.md) for GitHub releases or local text comparisons. Use a separate file for those snapshots. An outage, unavailable DOI, or disappeared relation is not a downgrade. Check `unverified` alongside `changes`. A partial run exits with code 1 but still produces a report. An explicit save on a partial run advances only successfully observed records and retains prior evidence.

## Reproduce a change offline

The included DOI and responses are fictional. Use an empty temporary directory to isolate the demo from a live snapshot.

```sh
demo_dir=$(mktemp -d)
python3 scripts/watchlist.py --watchlist references/watchlist-demo.txt \
  --state "$demo_dir/state.json" --fixture references/watchlist-before.json --save
python3 scripts/watchlist.py --watchlist references/watchlist-demo.txt \
  --state "$demo_dir/state.json" --fixture references/watchlist-after.json --save
python3 scripts/watchlist.py --watchlist references/watchlist-demo.txt \
  --state "$demo_dir/state.json" --fixture references/watchlist-after.json
```

The first command establishes the baseline, the second reports one `is-preprint-of` relation, and the third reports no new change. Run the command again whenever you need an update. It creates no subscription or automatic alerts.
