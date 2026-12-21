# A preprint with two journal DOI links

[Back to AIDD-Skills](../README.md) · [中文说明](../README.zh-CN.md) · [Source guide](../skills/aidd-papertracker/references/sources.md)

A search for *Dissecting mechanisms of ligand binding and conformational changes in the glutamine-binding protein* yields several identifiers. How many studies should appear in a reading list?

```sh
pt=skills/aidd-papertracker/scripts
python3 "$pt/papers.py" watch --doi 10.1101/2023.08.02.551720 --follow --format json
```

## Inspect the evidence

On 2026-12-21 the query returned three records connected by explicit links. Provider metadata can change. The command follows journal links one step from the supplied preprint.

| Record | Identifier | Where the link came from |
| --- | --- | --- |
| bioRxiv, version 2 observed | [10.1101/2023.08.02.551720](https://doi.org/10.1101/2023.08.02.551720) | [bioRxiv version history](https://api.biorxiv.org/details/biorxiv/10.1101/2023.08.02.551720/na/json) |
| eLife article | [10.7554/eLife.95304](https://doi.org/10.7554/eLife.95304) | [bioRxiv](https://api.biorxiv.org/details/biorxiv/10.1101/2023.08.02.551720/na/json) and [Crossref](https://api.crossref.org/works/10.1101/2023.08.02.551720) |
| eLife version-specific record | [10.7554/eLife.95304.3](https://doi.org/10.7554/eLife.95304.3) | [Crossref preprint relations](https://api.crossref.org/works/10.1101/2023.08.02.551720) |

Keep **one reading-list entry** with all three identifiers. Check `linked_records` for the group and `publication_evidence` for the source of each link. A matching title alone would not create this group. Read the actual versions to determine which experiments, tables or conclusions changed.

## Compare two checks

Here is a separate example using the PocketLens review and its public repository. Use the same identifiers each time and keep the output directory for your next check.

```sh
pt=skills/aidd-papertracker/scripts
out=$(mktemp -d)
echo "$out"
python3 "$pt/papers.py" watch --doi 10.1039/D6DD00558F --repo qianrong0709/PocketLens \
  --save "$out/first.json"
# Run later, keeping the same directory.
python3 "$pt/papers.py" watch --doi 10.1039/D6DD00558F --repo qianrong0709/PocketLens \
  --previous "$out/first.json" --save "$out/second.json"
```

Check warnings before interpreting changes. A repository push can reflect a documentation update. For a repeatable offline example, run `python3 skills/aidd-papertracker/scripts/papers.py demo` or try the [persistent DOI watchlist](../skills/aidd-papertracker/references/watchlist.md).

## 中文解读

这次查询返回了一条预印本记录和两条期刊记录。它们之间有可追溯的关联，组会选文时可以合并成一项，引用时保留你实际阅读的版本。没有查到关联时，先核对期刊和预印本原始页面。判断是否新增实验，需要对照两版正文。
