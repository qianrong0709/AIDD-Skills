# AIDD-Skills

**Which baselines can use the inputs I have? Has the preprint I cited appeared in a journal?**

[中文说明](README.zh-CN.md) · [Compare four methods](examples/compare.md) · [Trace a preprint](examples/paper.md) · [Roadmap](#roadmap)

Two independent agent skills for AI-driven drug discovery. Run the Python tools directly or ask an agent to interpret the evidence. Both work without paid API keys or a Notion account.

| Skill | Question it helps answer | Coverage |
| --- | --- | --- |
| [AIDD-PaperTracker](skills/aidd-papertracker/SKILL.md) | Did this preprint appear in a journal? Has its code changed since my last check? | 22 journals, bioRxiv, ChemRxiv, public GitHub metadata |
| [PocketLens](skills/pocketlens/SKILL.md) | Which baselines can use my pocket inputs? What information did the authors supply? | 59 methods, 74 configurations, field-level references |

## Which methods fit my inputs?

![PocketLens checks six configurations for a prepared pocket and atom count. The Apo2Mol prepared route and TargetDiff match the listed inputs.](assets/demos/pocketlens.gif)

[Read the six configurations](examples/compare.md) · [Watch the paper tracker](#aidd-papertracker)

Run `python3 examples/demo.py compare` offline from the repository root. Two configurations match the listed inputs. Before comparing results, check how the pocket was located and how the atom count was chosen.

## Try both offline

Use Python 3.10 or newer. No pip installation is needed. Run from the repository root.

```sh
git clone https://github.com/qianrong0709/AIDD-Skills.git
cd AIDD-Skills
python3 skills/aidd-papertracker/scripts/papers.py demo
python3 skills/pocketlens/scripts/pocketlens.py MolCRAFT TargetDiff DiffSBDD Apo2Mol --task "De novo" --markdown
```

The PaperTracker demo uses fictional records. PocketLens uses a curated snapshot of published methods.

## Add to an agent

In Codex, ask for both skills or select one directory.

> Use `$skill-installer` to install `skills/pocketlens` and `skills/aidd-papertracker` from `qianrong0709/AIDD-Skills`, branch `main`.

Start a new session. For another compatible agent, copy the complete skill folders into the agent's skills directory or use the [skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add qianrong0709/AIDD-Skills --skill pocketlens
npx skills add qianrong0709/AIDD-Skills --skill aidd-papertracker
```

## AIDD-PaperTracker

![AIDD-PaperTracker follows a bioRxiv preprint to two linked eLife DOI records, one of them version-specific.](assets/demos/papertracker.gif)

[One preprint, three linked DOI records](examples/paper.md). One of the two eLife DOIs identifies a specific version. Keep the group together in your reading list.

```sh
python3 examples/demo.py trace 10.1101/2023.08.02.551720
```

Both GIFs replay terminal output recorded on 2026-12-23 with timing adjusted for readability. The [demo script](examples/demo.py) runs the existing commands and displays selected JSON fields. DOI lookup needs internet access and the metadata can change.

> `$aidd-papertracker` Find studies on pocket-conditioned generation from the last week. Separate preprints from journal articles, link the evidence, and flag any missing sources.

```sh
pt=skills/aidd-papertracker/scripts
python3 "$pt/tracker.py" 10.1039/D6DD00558F
python3 "$pt/papers.py" watch --doi 10.1101/2023.08.02.551720 --follow
out=$(mktemp -d)
python3 "$pt/papers.py" discover --days 7 --topic "molecular generation" --save "$out/reading.json"
python3 "$pt/papers.py" import "$out/reading.json" --format csv > "$out/reading.csv"
```

- For a fixed list of DOIs, keep using [watchlist.py](skills/aidd-papertracker/references/watchlist.md). Its state keeps confirmed evidence through outages and prevents duplicate alerts. Use separate paths for this state and the new multi-source snapshots.
- Discovery uses [48 screening entries](skills/aidd-papertracker/references/scope.json) derived from [AIDD Paper Digest](https://github.com/qianrong0709/notion-arxiv-digest). Repeated `--topic` values replace the default keywords. Review hits in context. The optional `--focused` filter requires both computational and biomedical cues and can miss relevant work.
- Track explicit public identifiers. Use `--save first.json`, then repeat the same query with `--previous first.json --save second.json` in a private folder. Each watch command runs once. No account writes or background jobs are enabled.
- Missing metadata cannot rule out publication. Distinct DOI records can describe the same study. Abstracts and release tags alone cannot establish changes in experiments. See the [worked example](examples/paper.md).
- Public lookups contact Crossref, bioRxiv and GitHub as needed. Topics are screened locally. The multi-source CLI returns exit code 2 with a partial report if coverage is incomplete. Check [sources, dates and limits](skills/aidd-papertracker/references/sources.md).

## PocketLens

> `$pocketlens` I have a localized apo pocket and a ligand atom count. Which baselines need extra information? Distinguish pocket selection from ligand initialization.

```sh
python3 skills/pocketlens/scripts/pocketlens.py --summary
python3 skills/pocketlens/scripts/pocketlens.py --family adaptability --list
python3 skills/pocketlens/scripts/pocketlens.py --table 4 --markdown
python3 skills/pocketlens/scripts/pocketlens.py FLOWR OMTRA --input-scope entrypoint --markdown
python3 skills/pocketlens/scripts/pocketlens.py --task "De novo" --available "Prepared protein pocket,Ligand atom count" --json
python3 skills/pocketlens/scripts/pocketlens.py --check-text related-work.md --task "De novo"
```

[Browse the 59 methods](skills/pocketlens/references/method-index.md) · [Open Methods Explorer](https://qianrong0709.github.io/PocketLens/#/methods) · [Offline JSON](skills/pocketlens/references/atlas.json)

The 2026-12-24 catalog maps 29 core methods and two related approaches to Table 1 of the review. Table 4 adds study context for eight methods. PGMG, ECloudGen and PocketGPT are listed separately because a molecular string still needs a bound pose.

We inspected the inference code for 66 configurations. The other eight have paper-level input conditions. Even a full input match on those records returns `partial`.

[Reproducibility notes](skills/pocketlens/references/reproducibility.md) cover all 74 configurations. For [45 configurations](https://qianrong0709.github.io/PocketLens/#/methods?entry=Code+inspected&weights=File+listed&split=Code+inspected&protocol=Code+inspected), we found code for inference, split selection and evaluation plus a listed weight file or archive. We did not load checkpoints or run the models. Run `python3 skills/pocketlens/scripts/pocketlens.py --gap any --list` for the outstanding items.

The [38-configuration follow-up](skills/pocketlens/references/reproducibility.md#evidence-gaps) resolved 18 evidence gaps. [29 configurations still have gaps](https://qianrong0709.github.io/PocketLens/#/methods?gap=Any+gap). A split selector can establish which partition is read without verifying every ID. Evaluation code may cover only a specific metric such as validity.

Use a local manuscript path for `related-work.md`. Name matches need manual citation review.

Use `--list` to see the accepted inputs. The [worked comparison](examples/compare.md) shows why pocket localization, ligand size and protein flexibility matter. A valid performance comparison still requires a matched split, sampling budget, scoring protocol and failure policy. The skill does not run the models or claim to reproduce their scores.

## Roadmap

| Status | Project | Scope |
| --- | --- | --- |
| Available | AIDD-PaperTracker | Literature discovery, DOI relations and snapshot changes |
| Available | PocketLens | Configuration-level comparison and baseline selection |
| Planned | AIDD-Eval | Audit coverage, failures and aggregation across evaluation outputs |
| Planned | AIDD-DataCheck | Check dataset identity and train/test overlap across ligands and pockets |

## Verify and contribute

```sh
python3 -B -m unittest discover -s skills/pocketlens/tests -v
python3 -B -m unittest discover -s skills/aidd-papertracker/tests -v
```

For a correction, include a public paper, section or pinned code link and identify the configuration or record affected. For a screening bug, use a minimal synthetic example. Keep private data, credentials and unpublished work out of issues.

## Research context

PocketLens accompanies Rong Qian et al., [*Pocket-based 3D molecular generation: binding-environment representations and pocket adaptability*](https://doi.org/10.1039/D6DD00558F), **Digital Discovery**. Cite the original method papers for method-specific claims.
