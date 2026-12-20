---
name: pocketlens
description: Compare published pocket-conditioned 3D molecular generation methods and their evaluation protocols. Use to audit inference inputs, apo versus holo assumptions, pocket flexibility, baseline comparability, or related-work coverage; not to run a model or rank candidates.
---

# PocketLens

Compare a specific experimental configuration, not just a method name. Run the bundled read-only catalog tool from this skill folder:

```sh
python3 scripts/pocketlens.py --list
python3 scripts/pocketlens.py Apo2Mol --json
python3 scripts/pocketlens.py --state Apo --list
```

The second command returns the separate Apo2Mol configurations to compare. Use an exact configuration ID to select one. Use `--available` with exact comma-separated catalog input labels to check whether listed inputs are available; this is not a reproducibility verdict. Use `--check-text` on a local manuscript to flag literal name mentions only, not to judge completeness.

## What to report

- State the task, the input structure and how the pocket was located, whether a reference ligand was available, and what the model actually outputs. Distinguish preparation-time information from model-time inputs; a pocket cropped with known holo information is not a blind apo search.
- Compare results only when the dataset, split, candidate budget, docking mode, and failure denominators are compatible. Keep missing or unaudited fields unknown; an unavailable match is not evidence of a research gap.
- Cite the per-configuration paper, code, or evaluation source and the section or other locator when available. If the catalog does not answer the question, identify the source and field still requiring verification. This catalog is a snapshot, not a systematic literature review.

The bundled catalog at `references/atlas.json` records its provenance. No API, model weights, docking software, or protein files are required.
