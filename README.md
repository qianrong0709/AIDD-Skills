# AIDD-Skills

Agent skills for reproducible AI-driven drug discovery research. Track papers from preprint to publication and compare pocket-based 3D molecular generation methods with source-linked evidence.

两个可以独立使用的科研技能：PaperTracker 追踪论文版本，PocketLens 核对方法的任务设定和推理条件。两者都不需要付费 API 或 Notion 账号。

| Skill | What it does | Status |
| --- | --- | --- |
| [PocketLens](skills/pocketlens/SKILL.md) | Compare 19 task configurations across 13 methods, including their inference inputs and evidence. | Available |
| [AIDD-PaperTracker](skills/aidd-papertracker/SKILL.md) | Look up papers, track a local DOI watchlist, and report newly observed publication and version links. | Available |
| AIDD-Eval | Audit comparability and denominators in molecular-generation evaluations. | Planned |
| AIDD-DataCheck | Check dataset overlap and whether a split supports the intended generalization claim. | Planned |

## Use in Codex

Ask Codex:

> Use `$skill-installer` to install `skills/pocketlens` and `skills/aidd-papertracker` from `qianrong0709/AIDD-Skills`, branch `main`.

Start a new session to pick up the installed skills. Try these prompts:

- **`$pocketlens`** Compare Apo2Mol's apo-input and reference-assisted settings. What extra information does each use? Cite the source for each setting.
- **`$aidd-papertracker`** Compare my DOI watchlist against my saved snapshot. Show only new deposited links, and list any checks that could not be verified separately.

The [PaperTracker offline demo](skills/aidd-papertracker/references/watchlist.md) shows a first run, a newly deposited publication link, and a repeat run with no new changes.

You can also run the Python tools directly; see each skill's instructions. No accounts or credentials are needed; a live literature lookup requires access to the public metadata provider. PocketLens compares reported evidence, not newly run benchmarks. PaperTracker reports what its sources establish; an absent link is not proof that a paper is unpublished.

## Related projects

- [PocketLens atlas](https://github.com/qianrong0709/PocketLens) and its companion [Digital Discovery review](https://doi.org/10.1039/D6DD00558F).
- [Notion paper digest](https://github.com/qianrong0709/notion-arxiv-digest), a separate feed-discovery and Notion workflow. AIDD-Skills does not change or depend on that workflow. Use the digest to find newly published papers, and PaperTracker to verify a particular paper or relation.

## Contributing

For a method record, include direct evidence for the particular task configuration and distinguish reported facts from missing details. For a paper relationship, include a DOI and provider evidence; a similar title alone is not enough. Keep tests offline and avoid adding unpublished manuscripts, credentials or local data.
