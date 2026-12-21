# PocketLens reproducibility notes

[Explore all 26 configurations](https://qianrong0709.github.io/PocketLens/#/methods?audit=Reviewed) · [Method index](method-index.md) · [Catalog](atlas.json) · 2026-12-21

These 26 configurations previously had only paper-level input conditions. The other 48 configurations are outside this audit. Each assessment applies to one route.

| Dimension | Evidence found | Limits |
|---|---|---|
| Inference entry | 19 code paths inspected | One paper offers partial code by request. Six task-specific entry points remain unverified. |
| Model weights | 15 listings of files or archives | One documented link, two incomplete references and eight unverified releases. Listing a file does not establish compatibility. |
| Data split | 12 code-level and nine paper-level descriptions | Four partial mappings and one unresolved partition. Membership was not independently reconstructed. |
| Protocol | Eight code-level and 17 paper-level descriptions | One partial record. Methods vary in pose processing, sample budget and aggregation. |

The inspection used source text and file metadata. No external model was executed and no checkpoint was deserialized. Repository paths may require adjustment. Links to ZIP files are labelled.

[Five configurations have code for the entry point, split and evaluation plus a weight listing](https://qianrong0709.github.io/PocketLens/#/methods?entry=Code+inspected&weights=File+listed&split=Code+inspected&protocol=Code+inspected). The code may refer to paths or benchmark variants that differ from the paper. Check the notes before comparing results.

## Evidence by configuration

| Method | Entry | Weights | Split | Protocol |
|---|---|---|---|---|
| [BindDM](#binddm-context) | Code inspected | Unverified | Code inspected | Code inspected |
| [CByG](#cbyg-properties) | Code inspected | File listed | Code inspected | Paper reports |
| [conDitar-dev](#conditar-properties) | Code inspected | File listed | Code inspected | Code inspected |
| [D3FG](#d3fg-groups) | Code inspected | Partial evidence | Code inspected | Paper reports |
| [DeCoDe](#decode-position) | Unverified | Unverified | Paper reports | Paper reports |
| [DecompOpt](#decompopt-local) | Code inspected | File listed | Code inspected | Code inspected |
| [DiffBP](#diffbp-joint) | Code inspected | Partial evidence | Code inspected | Paper reports |
| [DiffDecip](#diffdecip-scaffold) | Unverified | Unverified | Paper reports | Paper reports |
| [DiffFBDD](#difffbdd-fragments) | Unverified | Unverified | Unverified | Partial evidence |
| [DiffInt](#diffint-hbond) | Code inspected | File listed | Code inspected | Paper reports |
| [DiffPharma](#diffpharma-constraints) | Code inspected | File listed | Code inspected | Paper reports |
| [DynamicFlow](#dynamicflow-apo-like) | Unverified | Unverified | Paper reports | Paper reports |
| [ED2Mol](#ed2mol-density) | Code inspected | File listed | Partial evidence | Paper reports |
| [EDMolGPT](#edmolgpt-calculated) | Code inspected | File listed | Paper reports | Paper reports |
| [FLAG](#flag-motifs) | Code inspected | File listed | Partial evidence | Code inspected |
| [FlexSBDD](#flexsbdd-apo) | Unverified | Unverified | Paper reports | Paper reports |
| [FuncBind](#funcbind-small) | Code inspected | File listed | Paper reports | Paper reports |
| [GraphBP](#graphbp-atom) | Code inspected | File listed | Partial evidence | Paper reports |
| [IPDiff](#ipdiff-prior) | Code inspected | File listed | Code inspected | Code inspected |
| [IRDiff](#irdiff-retrieval) | Code inspected | File listed | Code inspected | Code inspected |
| [KGDiff](#kgdiff-guided) | Code inspected | File listed | Code inspected | Code inspected |
| [Lingo3DMol](#lingo3dmol-tokens) | Code inspected | File listed | Paper reports | Paper reports |
| [MolCode](#molcode-sbdd) | Unverified | Unverified | Paper reports | Paper reports |
| [NEAT-POCKET](#neat-pocket-atom) | Code inspected | File listed | Paper reports | Paper reports |
| [TAGMol](#tagmol-guided) | Code inspected | Author documentation | Code inspected | Code inspected |
| [Wang et al. (2022)](#wang-ed-experimental) | By request | Unverified | Partial evidence | Paper reports |

## binddm-context

**[BindDM · Binding subcomplex selection](https://qianrong0709.github.io/PocketLens/#/methods/binddm?config=binddm-context)** · [Original paper](https://ojs.aaai.org/index.php/AAAI/article/download/29162/30198)

**Inference entry** · Code inspected

sample.py restores the dataset from checkpoint metadata, then iterates over a configured range of test indices.

[sample.py#L134-L166](https://github.com/YangLing0818/BindDM/blob/bd0d53f9ba07ab45886036b987bf14ac21146a5a/sample.py#L134-L166) · [README.md#L18-L31](https://github.com/YangLing0818/BindDM/blob/bd0d53f9ba07ab45886036b987bf14ac21146a5a/README.md#L18-L31) · [configs/sampling.yml](https://github.com/YangLing0818/BindDM/blob/bd0d53f9ba07ab45886036b987bf14ac21146a5a/configs/sampling.yml)

**Model weights** · Unverified

configs/sampling.yml gives a directory placeholder for the checkpoint. No trained BindDM file was identified in the linked instructions or inspected tree.

[configs/sampling.yml#L1-L10](https://github.com/YangLing0818/BindDM/blob/bd0d53f9ba07ab45886036b987bf14ac21146a5a/configs/sampling.yml#L1-L10) · [README.md#L18-L36](https://github.com/YangLing0818/BindDM/blob/bd0d53f9ba07ab45886036b987bf14ac21146a5a/README.md#L18-L36)

**Dataset split** · Code inspected

The training configuration names CrossDocked v1.1 and crossdocked_pocket10_pose_split.pt. The inference script instead restores its data paths from the loaded checkpoint. The study reports 100,000 training pairs and 100 test proteins.

[configs/training.yml#L1-L5](https://github.com/YangLing0818/BindDM/blob/bd0d53f9ba07ab45886036b987bf14ac21146a5a/configs/training.yml#L1-L5) · [p. 5, experimental setup](https://ojs.aaai.org/index.php/AAAI/article/download/29162/30198)

**Evaluation protocol** · Code inspected

evaluate.py defaults to vina_score. Scores and locally minimizes the generated pose. Of the two Vina branches, only vina_dock adds redocking. The evaluator sets exhaustiveness to 16 by default.

[evaluate.py#L110-L126](https://github.com/YangLing0818/BindDM/blob/bd0d53f9ba07ab45886036b987bf14ac21146a5a/evaluate.py#L110-L126) · [evaluate.py#L45-L47](https://github.com/YangLing0818/BindDM/blob/bd0d53f9ba07ab45886036b987bf14ac21146a5a/evaluate.py#L45-L47)


## cbyg-properties

**[CByG · Property gradient integration](https://qianrong0709.github.io/PocketLens/#/methods/cbyg?config=cbyg-properties)** · [Original paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b6d0df730c5976ad918bbf4fb30afe7d-Abstract-Conference.html)

**Inference entry** · Code inspected

The NeurIPS supplement includes train_bfn_for_sample.py and a trainer.test call. The script changes to an author-local directory. Its default PDGFRb/sample_default.yaml was not found in the package. Verify the active guidance branch.

[NeurIPS supplement (ZIP) → source_code.zip → CByG/train_bfn_for_sample.py, lines 40–61, 169–228 and 358](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip) · [NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/config.yaml, data and evaluation](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip)

**Model weights** · File listed

The supplement lists checkpoints/last.ckpt and last.ckpt (44,544,642 bytes each). Their equality and coverage of all guided variants are unverified.

[NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/last.ckpt and last.ckpt](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip) · [NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/config.yaml, line 83](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip)

**Dataset split** · Code inspected

The saved pl_tr configuration selects CrossDocked pocket10 with crossdocked_pocket10_pose_split.pt. The alternative loader branch assigns the full dataset to train and test. Confirm the active branch and exact IDs.

[NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/config.yaml, lines 28–44](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip) · [NeurIPS supplement (ZIP) → source_code.zip → CByG/train_bfn_for_sample.py, lines 40–65](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip)

**Evaluation protocol** · Paper reports

The study uses 100 proposals per test protein across 100 proteins. Its score and docking columns span Vina, SMINA and GNINA. The packaged checkpoint configuration says 10 samples and vina_score. A default run would not establish this table.

[Section 6, Table 1](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b6d0df730c5976ad918bbf4fb30afe7d-Abstract-Conference.html) · [NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/config.yaml, lines 83–91](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip)


## conditar-properties

**[conDitar-dev · Developability-aware generation](https://qianrong0709.github.io/PocketLens/#/methods/conditar?config=conditar-properties)** · [Original paper](https://arxiv.org/abs/2607.12349)

**Inference entry** · Code inspected

scripts/paOPT/sample_with_opt.py consumes the protein and ligand paths, optimization keys and model configuration. The optional ligand on the plain generator cannot be assumed optional on this branch.

[scripts/paOPT/sample_with_opt.py#L262-L315](https://github.com/ninglab/conDitar-dev/blob/8b322d0f08b973bce4c8e30d8517e30b5c65f342/scripts/paOPT/sample_with_opt.py#L262-L315) · [README.md#L146-L166](https://github.com/ninglab/conDitar-dev/blob/8b322d0f08b973bce4c8e30d8517e30b5c65f342/README.md#L146-L166)

**Model weights** · File listed

The release folder lists Diff.pt and PocketAE.pt. configs/sample.yml has author-specific absolute paths. Any extra property-prediction dependencies require separate checks.

[checkpoints, Diff.pt and PocketAE.pt](https://drive.google.com/drive/folders/1KOo-g2oAjAAYRrEtOkzBSRII6tPbjHUT) · [configs/sample.yml#L35-L43](https://github.com/ninglab/conDitar-dev/blob/8b322d0f08b973bce4c8e30d8517e30b5c65f342/configs/sample.yml#L35-L43) · [README.md#L111-L113](https://github.com/ninglab/conDitar-dev/blob/8b322d0f08b973bce4c8e30d8517e30b5c65f342/README.md#L111-L113)

**Dataset split** · Code inspected

CrossDocked v1.1 uses split_by_name.pt for train/test and crossdocked_trainval_split.pt for train/validation. The study uses 100 CrossDocked test complexes, separate from its additional evaluation set.

[configs/train_diffusion.yml#L19-L23](https://github.com/ninglab/conDitar-dev/blob/8b322d0f08b973bce4c8e30d8517e30b5c65f342/configs/train_diffusion.yml#L19-L23) · [data/split/split_by_name.pt](https://github.com/ninglab/conDitar-dev/blob/8b322d0f08b973bce4c8e30d8517e30b5c65f342/data/split/split_by_name.pt) · [data/split/crossdocked_trainval_split.pt](https://github.com/ninglab/conDitar-dev/blob/8b322d0f08b973bce4c8e30d8517e30b5c65f342/data/split/crossdocked_trainval_split.pt) · [p. 4, CD test data](https://arxiv.org/abs/2607.12349)

**Evaluation protocol** · Code inspected

The README example selects vina_score. evaluate_mol.py computes direct and locally minimized scores for this path. Vina Dock in the paper requires the explicit docking branch.

[scripts/conDitar/evaluate_mol.py#L129-L149](https://github.com/ninglab/conDitar-dev/blob/8b322d0f08b973bce4c8e30d8517e30b5c65f342/scripts/conDitar/evaluate_mol.py#L129-L149) · [README.md#L169-L176](https://github.com/ninglab/conDitar-dev/blob/8b322d0f08b973bce4c8e30d8517e30b5c65f342/README.md#L169-L176) · [p. 5, evaluation metrics](https://arxiv.org/abs/2607.12349)


## d3fg-groups

**[D3FG · Functional-group construction](https://qianrong0709.github.io/PocketLens/#/methods/d3fg?config=d3fg-groups)** · [Original paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/6cdd4ce9330025967dd1ed0bed3010f5-Abstract.html)

**Inference entry** · Code inspected

The original archive contains generate.py and configs/generate/fg_linker_stage.yml. The authors also point to CBGBench, which separates functional-group and linker configurations. Keep the two implementations distinct.

[d3fg.zip → d3fg/generate.py, lines 15–44 and configs/generate/fg_linker_stage.yml](https://github.com/EDAPINENUT/D3FG/blob/4a14484cd3e6bb0f214b52dc11de472b3bbafa67/d3fg.zip) · [README.md#L6-L9](https://github.com/EDAPINENUT/D3FG/blob/4a14484cd3e6bb0f214b52dc11de472b3bbafa67/README.md#L6-L9) · [sample.py#L54-L57](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/sample.py#L54-L57)

**Model weights** · Partial evidence

CBGBench names 951000.pt and 4840000.pt for separate stages, but its weight table is unfinished. The original archive does not establish an accessible trained pair.

[README.MD#L144-L165](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/README.MD#L144-L165) · [configs/denovo/test/d3fg_fg.yml#L1-L4](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/d3fg_fg.yml#L1-L4) · [configs/denovo/test/d3fg_linker.yml#L1-L4](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/d3fg_linker.yml#L1-L4) · [d3fg.zip → d3fg/generate.py, runner and size models](https://github.com/EDAPINENUT/D3FG/blob/4a14484cd3e6bb0f214b52dc11de472b3bbafa67/d3fg.zip)

**Dataset split** · Code inspected

The original two-stage file uses crossdocked_pocket10 and split_by_name.pt. CBGBench instead names split_by_name_10m.pt. The paper reports 100,000 pairs and 100 evaluation complexes.

[d3fg.zip → d3fg/configs/generate/fg_linker_stage.yml, dataset](https://github.com/EDAPINENUT/D3FG/blob/4a14484cd3e6bb0f214b52dc11de472b3bbafa67/d3fg.zip) · [configs/denovo/test/d3fg_fg.yml#L6-L10](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/d3fg_fg.yml#L6-L10) · [p. 7, experimental setup](https://arxiv.org/pdf/2306.13769)

**Evaluation protocol** · Paper reports

The study collects 100 valid molecules per pocket, reconstructs bonds with Open Babel and refines with UFF before evaluation. Vina and Gnina docking are distinct metrics. The CBGBench configuration requests 200 samples.

[pp. 7–8, setup and affinity evaluation](https://arxiv.org/pdf/2306.13769) · [configs/denovo/test/d3fg_fg.yml#L38-L41](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/d3fg_fg.yml#L38-L41)


## decode-position

**[DeCoDe · Position and conformation factors](https://qianrong0709.github.io/PocketLens/#/methods/decode?config=decode-position)** · [Original paper](https://proceedings.mlr.press/v306/yang26z.html)

**Inference entry** · Unverified

The proceedings describe DeCoDe and an IRDiff-based extension. No dedicated author sampling script for this version was verified.

[Methods and experimental setup](https://proceedings.mlr.press/v306/yang26z.html)

**Model weights** · Unverified

No matching trained DeCoDe checkpoint identified. A baseline TargetDiff checkpoint cannot establish this method.

[Experiments and Table 1](https://proceedings.mlr.press/v306/yang26z.html)

**Dataset split** · Paper reports

CrossDocked2020 uses 100,000 training complexes and 100 held-out complexes after sequence-based separation below 30% identity. This row covers the TargetDiff-based version.

[p. 6, datasets and Table 1](https://proceedings.mlr.press/v306/yang26z.html)

**Evaluation protocol** · Paper reports

AutoDock Vina measures the original pose, a locally minimized pose and a fully redocked pose. High affinity compares proposals against the native ligand. Separate the IRDiff extension.

[p. 6, evaluation metrics](https://proceedings.mlr.press/v306/yang26z.html)


## decompopt-local

**[DecompOpt · Local molecular optimization](https://qianrong0709.github.io/PocketLens/#/methods/decompopt?config=decompopt-local)** · [Original paper](https://openreview.net/forum?id=Y3BbxvAQS9)

**Inference entry** · Code inspected

scripts/run/sample_compose.sh selects a prior by target index, uses saved arms when available and invokes sample_diffusion_decomp_compose.py. Machine-specific data paths require remapping.

[scripts/run/sample_compose.sh#L8-L59](https://github.com/bytedance/DecompOpt/blob/d4f4bb192eb61e6633dd432bbe7dfddca0faf769/scripts/run/sample_compose.sh#L8-L59) · [scripts/sample_diffusion_decomp_compose.py#L559-L572](https://github.com/bytedance/DecompOpt/blob/d4f4bb192eb61e6633dd432bbe7dfddca0faf769/scripts/sample_diffusion_decomp_compose.py#L559-L572) · [README.md#L38-L47](https://github.com/bytedance/DecompOpt/blob/d4f4bb192eb61e6633dd432bbe7dfddca0faf769/README.md#L38-L47)

**Model weights** · File listed

Hugging Face lists decompdiff.pt and decompopt.pt, plus arm information, priors and size models. The wrapper refers to cond_decompdiff.pt on one branch. Verify the intended mapping.

[Files, two .pt models, test_index.pkl and beta_priors.zip](https://huggingface.co/datasets/Annie37/DecompOpt/tree/main) · [scripts/run/sample_compose.sh#L38-L52](https://github.com/bytedance/DecompOpt/blob/d4f4bb192eb61e6633dd432bbe7dfddca0faf769/scripts/run/sample_compose.sh#L38-L52)

**Dataset split** · Code inspected

The sampling YAML uses split_by_name.pt. The release also lists a test index and auxiliary prior files. The study aggregates results over 100 test proteins.

[configs/sampling_10_ret.yml#L1-L6](https://github.com/bytedance/DecompOpt/blob/d4f4bb192eb61e6633dd432bbe7dfddca0faf769/configs/sampling_10_ret.yml#L1-L6) · [README.md#L38-L41](https://github.com/bytedance/DecompOpt/blob/d4f4bb192eb61e6633dd432bbe7dfddca0faf769/README.md#L38-L41) · [p. 7, evaluation](https://arxiv.org/pdf/2403.13829)

**Evaluation protocol** · Code inspected

eval_vina_full.sh requests vina_full. The evaluator collects score-only, locally minimized and redocked poses. Distinguish this final evaluation from intermediate arm selection.

[scripts/run/eval_vina_full.sh#L31-L41](https://github.com/bytedance/DecompOpt/blob/d4f4bb192eb61e6633dd432bbe7dfddca0faf769/scripts/run/eval_vina_full.sh#L31-L41) · [scripts/evaluate_mol_in_place_compose.py#L156-L178](https://github.com/bytedance/DecompOpt/blob/d4f4bb192eb61e6633dd432bbe7dfddca0faf769/scripts/evaluate_mol_in_place_compose.py#L156-L178) · [scripts/run/sample_compose.sh#L74-L82](https://github.com/bytedance/DecompOpt/blob/d4f4bb192eb61e6633dd432bbe7dfddca0faf769/scripts/run/sample_compose.sh#L74-L82)


## diffbp-joint

**[DiffBP · Joint ligand atom generation](https://qianrong0709.github.io/PocketLens/#/methods/diffbp?config=diffbp-joint)** · [Original paper](https://doi.org/10.1039/D4SC05894A)

**Inference entry** · Code inspected

The paper repository delegates to CBGBench. Its sample.py names configs/denovo/test/diffbp.yml for de novo sampling. The loader appends a tag and checkpoint suffix to a path already ending in .pt. Reconcile this before use.

[configs/denovo/test/diffbp.yml#L1-L19](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/diffbp.yml#L1-L19) · [sample.py#L54-L57](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/sample.py#L54-L57) · [sample.py#L109-L123](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/sample.py#L109-L123) · [README.md#L6-L9](https://github.com/EDAPINENUT/DiffBP/blob/9f6482109917d03a44d22f44df6fe2215ef7fe6c/README.md#L6-L9)

**Model weights** · Partial evidence

The benchmark names 4848000.pt, but its pretrained-weight table is unfinished. A matching accessible weight file was not verified.

[configs/denovo/test/diffbp.yml#L1-L4](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/diffbp.yml#L1-L4) · [README.MD#L144-L165](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/README.MD#L144-L165)

**Dataset split** · Code inspected

CBGBench uses the v1.1 pocket10 data with split_by_name_10m.pt. The original paper follows GraphBP and LiGAN. Equivalence of these partitions is unresolved.

[configs/denovo/test/diffbp.yml#L6-L12](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/diffbp.yml#L6-L12) · [Section 5.1, datasets](https://arxiv.org/pdf/2211.11214)

**Evaluation protocol** · Paper reports

The original paper uses the Gnina CNN affinity estimate for relative binding and the share of better-than-reference proposals. The benchmark implementation can have a different evaluator.

[Section 5.1, metrics](https://arxiv.org/pdf/2211.11214)


## diffdecip-scaffold

**[DiffDecip · Scaffold decoration](https://qianrong0709.github.io/PocketLens/#/methods/diffdecip?config=diffdecip-scaffold)** · [Original paper](https://arxiv.org/abs/2505.05874)

**Inference entry** · Unverified

The paper describes pocket, scaffold and conservation inputs. No released inference command matching this task was verified.

[Methods and sampling description](https://arxiv.org/abs/2505.05874)

**Model weights** · Unverified

A dedicated DiffDecip checkpoint was not identified in the checked sources. The IPDiff prior alone would not cover this task.

[Model description and experimental setup](https://arxiv.org/abs/2505.05874)

**Dataset split** · Paper reports

Scaffold and R-group decomposition yields 76,370 training tuples and 49 test tuples from the original 100,000 / 100 CrossDocked pair split. Report tuple counts for this task.

[p. 2, dataset construction](https://arxiv.org/abs/2505.05874)

**Evaluation protocol** · Paper reports

The authors sample 100 candidates per test pocket and calculate Vina scores using QVina docking. Conservation-specific results are for a further subset.

[p. 5, metrics](https://arxiv.org/abs/2505.05874)


## difffbdd-fragments

**[DiffFBDD · Pocket-conditioned fragment generation](https://qianrong0709.github.io/PocketLens/#/methods/difffbdd?config=difffbdd-fragments)** · [Original paper](https://doi.org/10.1109/JBHI.2024.3491318)

**Inference entry** · Unverified

The publication names haichengyi/DiffFBDD. The GitHub API returned 404 for that path at the audit date. No alternate author implementation was verified.

[Abstract, code availability statement](https://doi.org/10.1109/JBHI.2024.3491318) · [Abstract, final sentence naming the repository](https://pubmed.ncbi.nlm.nih.gov/39495691/)

**Model weights** · Unverified

The cited repository could not be accessed. No checkpoint could be matched to this paper.

[Abstract, final sentence naming the repository](https://pubmed.ncbi.nlm.nih.gov/39495691/)

**Dataset split** · Unverified

The accessible abstract does not establish exact train and test membership. A conventional CrossDocked split has not been assigned.

[Abstract, code availability statement](https://doi.org/10.1109/JBHI.2024.3491318)

**Evaluation protocol** · Partial evidence

The abstract reports affinity, validity, uniqueness and novelty. The docking engine, sampling denominator and pose treatment could not be established from the accessible record.

[Abstract, code availability statement](https://doi.org/10.1109/JBHI.2024.3491318)


## diffint-hbond

**[DiffInt · Specified hydrogen bonds](https://qianrong0709.github.io/PocketLens/#/methods/diffint?config=diffint-hbond)** · [Original paper](https://doi.org/10.1021/acs.jcim.4c01385)

**Inference entry** · Code inspected

test_npz.py reads the processed test.npz and a checkpoint. hbond_double.py prepares interaction features before sampling. The single-complex script is a separate route.

[test_npz.py#L53-L105](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/test_npz.py#L53-L105) · [README.md#L69-L94](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/README.md#L69-L94)

**Model weights** · File listed

best_model.ckpt is present in the official tree (77,508,580 bytes).

[checkpoints/best_model.ckpt](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/checkpoints/best_model.ckpt) · [README.md#L90-L94](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/README.md#L90-L94)

**Dataset split** · Code inspected

CrossDocked split_by_name.pt. Preprocessing samples 300 training entries for validation without removing them from training. Treat validation as overlapping.

[process_crossdock.py#L274-L286](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/process_crossdock.py#L274-L286)

**Evaluation protocol** · Paper reports

The main benchmark generates 100 ligands for each of 100 proteins. Hydrogen-bond reconstruction uses raw poses from 93 pockets with reference bonds. Its ratio can exceed one.

[Results, Table 1 and hydrogen-bond reconstruction](https://doi.org/10.1021/acs.jcim.4c01385) · [Table 4, DiffInt and footnote b](https://doi.org/10.1039/D6DD00558F)


## diffpharma-constraints

**[DiffPharma · Interaction constraints](https://qianrong0709.github.io/PocketLens/#/methods/diffpharma?config=diffpharma-constraints)** · [Original paper](https://doi.org/10.1038/s44386-026-00040-x)

**Inference entry** · Code inspected

test_npz.py reads a processed test.npz with pocket features and separate hydrogen-bond and hydrophobic interaction tensors. The single-structure script is a different interface.

[test_npz.py#L54-L99](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/test_npz.py#L54-L99) · [test_npz.py#L121-L142](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/test_npz.py#L121-L142) · [README.md#L69-L95](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/README.md#L69-L95)

**Model weights** · File listed

Zenodo lists DiffPharma_best.ckpt, dataset.zip and generated_molecules.zip as distinct files. Only the first is a checkpoint.

[Files, DiffPharma_best.ckpt](https://zenodo.org/records/15428723) · [README.md#L83-L95](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/README.md#L83-L95)

**Dataset split** · Code inspected

CrossDocked split_by_name.pt. Preprocessing samples 300 training entries for validation without removing them from training. Treat validation as overlapping. The paper reports 100,000 training and 100 test pairs before preprocessing losses.

[process_crossdock.py#L274-L286](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/process_crossdock.py#L274-L286) · [Methods, clustering and data split](https://doi.org/10.1038/s44386-026-00040-x)

**Evaluation protocol** · Paper reports

For each of 100 test complexes, 100 ligands are generated. Cosine similarity compares residue-wise interaction patterns to the reference. The Vina-GPU+ redocking illustration is a separate analysis.

[Results, interaction reproducibility and Fig. 5](https://doi.org/10.1038/s44386-026-00040-x) · [Supplementary Tables 1–3](https://static-content.springer.com/esm/art%3A10.1038%2Fs44386-026-00040-x/MediaObjects/44386_2026_40_MOESM1_ESM.pdf)


## dynamicflow-apo-like

**[DynamicFlow · Predicted apo-like starting pocket](https://qianrong0709.github.io/PocketLens/#/methods/dynamicflow?config=dynamicflow-apo-like)** · [Original paper](https://openreview.net/forum?id=9qS3HzSDNv)

**Inference entry** · Unverified

The paper specifies the sampling procedure. No corresponding public author entry point was verified.

[Method and experiment sections](https://openreview.net/forum?id=9qS3HzSDNv)

**Model weights** · Unverified

A public checkpoint for the reported full-atom model was not verified.

[Paper and supplemental information](https://openreview.net/forum?id=9qS3HzSDNv)

**Dataset split** · Paper reports

The study selects 50 complexes outside training. It excludes 6SD9 for a Vina scoring problem. The input is apo-like and the training conformations include simulation-derived structures.

[p. 9, Evaluation and dataset appendix](https://arxiv.org/pdf/2503.03989) · [Section 4, DynamicFlow](https://doi.org/10.1039/D6DD00558F)

**Evaluation protocol** · Paper reports

The reported Vina Score is Vina minimize. For each target the study selects the best of 100 molecules, excludes 6SD9 and reports mean and standard deviation. This statistic cannot be pooled with all-sample raw scores.

[p. 9, Evaluation and dataset appendix](https://arxiv.org/pdf/2503.03989)


## ed2mol-density

**[ED2Mol · Predicted density and fragment extension](https://qianrong0709.github.io/PocketLens/#/methods/ed2mol?config=ed2mol-density)** · [Original paper](https://doi.org/10.1038/s42256-025-01095-7)

**Inference entry** · Code inspected

Generate.py reads configs/denovo.yml with receptor coordinates, a pocket center and the supplied fragment libraries. The reference core is empty here. The hit-optimization example uses a different configuration.

[configs/denovo.yml#L5-L17](https://github.com/pineappleK/ED2Mol/blob/3205639a1bf0d8d126f67e7f2a88e48387f5e32a/configs/denovo.yml#L5-L17) · [README.md#L41-L62](https://github.com/pineappleK/ED2Mol/blob/3205639a1bf0d8d126f67e7f2a88e48387f5e32a/README.md#L41-L62) · [Generate.py#L23-L49](https://github.com/pineappleK/ED2Mol/blob/3205639a1bf0d8d126f67e7f2a88e48387f5e32a/Generate.py#L23-L49)

**Model weights** · File listed

Release v1.1 lists weights.zip. The configuration expects GPPM.pth, TAPM.pth and Pocket2ED.pt. The README links v1.0 in prose and v1.1 in its example. Archive contents were not loaded.

[Release assets, weights.zip](https://github.com/pineappleK/ED2Mol/releases/tag/v1.1) · [README.md#L26-L30](https://github.com/pineappleK/ED2Mol/blob/3205639a1bf0d8d126f67e7f2a88e48387f5e32a/README.md#L26-L30) · [configs/denovo.yml#L5-L17](https://github.com/pineappleK/ED2Mol/blob/3205639a1bf0d8d126f67e7f2a88e48387f5e32a/configs/denovo.yml#L5-L17)

**Dataset split** · Partial evidence

The PDB density extraction and ZINC fragment extension training data are distinct. DUD-E and ASB-E are evaluation sets. The exact training and test membership overlap is unresolved.

[Data availability, separate training sources](https://doi.org/10.1038/s42256-025-01095-7) · [ED extraction and fragment extension archives](https://zenodo.org/records/14825546) · [Supplementary Tables 2–3](https://static-content.springer.com/esm/art%3A10.1038%2Fs42256-025-01095-7/MediaObjects/42256_2025_1095_MOESM1_ESM.pdf)

**Evaluation protocol** · Paper reports

In the de novo comparison the authors request 1,000 outputs per baseline, minimize with SMINA and retain successful generations. Binding efficiency divides minimized affinity by heavy-atom count. PoseBusters pass and failure rates have different directions.

[Section S3, implementation of baselines and Supplementary Tables 1–3](https://static-content.springer.com/esm/art%3A10.1038%2Fs42256-025-01095-7/MediaObjects/42256_2025_1095_MOESM1_ESM.pdf) · [Table 4, separate hit-optimization example](https://doi.org/10.1039/D6DD00558F)


## edmolgpt-calculated

**[EDMolGPT · Holo-filler density with reference cues](https://qianrong0709.github.io/PocketLens/#/methods/edmolgpt?config=edmolgpt-calculated)** · [Original paper](https://proceedings.mlr.press/v306/chen26ai.html)

**Inference entry** · Code inspected

main.py reads typed density points from an input directory and loads the selected model. Explicit input and model paths are needed because the parser defaults are empty. The template without paths is incomplete.

[main.py#L77-L95](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/main.py#L77-L95) · [main.py#L185-L199](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/main.py#L185-L199) · [README.md#L64-L75](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/README.md#L64-L75)

**Model weights** · File listed

The authors’ folder lists caled_ckpt.pt and exped_ckpt.pt. This record covers the calculated-density branch only.

[edmolgpt_ckpt, two files](https://drive.google.com/drive/folders/1ws1crHd4CmQqdRvipnG-zVC5wnHc_IkP) · [README.md#L64-L75](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/README.md#L64-L75)

**Dataset split** · Paper reports

Approximately two million filtered molecules supply calculated-density pretraining. DUD-E has 101 receptors for CalED. The 92 matched experimental structures belong to ExpED.

[Section 4.1 and Appendix F.1](https://proceedings.mlr.press/v306/chen26ai.html)

**Evaluation protocol** · Paper reports

The paper generates 1,000 molecules per receptor. It evaluates ECFP4 recovery above 0.5 and Glide SP min-in-place versus redocking. The public parser defaults to 100, so sample budgets differ.

[Section 4.1, recovery and binding affinity](https://proceedings.mlr.press/v306/chen26ai.html) · [main.py#L185-L190](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/main.py#L185-L190)


## flag-motifs

**[FLAG · Sequential motif construction](https://qianrong0709.github.io/PocketLens/#/methods/flag?config=flag-motifs)** · [Original paper](https://openreview.net/forum?id=Rq13idF0F73)

**Inference entry** · Code inspected

motif_sample.py reads an indexed test pair, the ligand-derived center, a motif vocabulary and the configured weights.

[motif_sample.py#L495-L517](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/motif_sample.py#L495-L517) · [motif_sample.py#L462-L475](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/motif_sample.py#L462-L475) · [configs/sample.yml#L1-L15](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/configs/sample.yml#L1-L15)

**Model weights** · File listed

The linked FLAG folder lists pretrained.pt. The separately linked flag_gen.pt contains generated structures.

[FLAG_checkpoint, pretrained.pt](https://drive.google.com/drive/folders/1NI-Tl7YzyMsfljEZXaTxbpuiO7lvUBt9) · [README.md#L42-L50](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/README.md#L42-L50)

**Dataset split** · Partial evidence

The release includes data/split_by_name.pt. The data README describes CrossDocked, but configs/sample.yml points to pdbbind_pocket10. Do not assert identical split membership without checking the files.

[configs/sample.yml#L1-L7](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/configs/sample.yml#L1-L7) · [data/README.md#L1-L4](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/data/README.md#L1-L4) · [data/split_by_name.pt](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/data/split_by_name.pt)

**Evaluation protocol** · Code inspected

The sampling script scores, optimizes and then docks with Vina. It retrieves the top docked energy. This script path is distinct from the QVina wrapper in utils/docking.py.

[motif_sample.py#L135-L148](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/motif_sample.py#L135-L148) · [motif_sample.py#L578-L585](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/motif_sample.py#L578-L585) · [utils/docking.py#L123-L131](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/utils/docking.py#L123-L131)


## flexsbdd-apo

**[FlexSBDD · Local protein adjustment](https://qianrong0709.github.io/PocketLens/#/methods/flexsbdd?config=flexsbdd-apo)** · [Original paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/60fb8cf8000f0386063fb24ead366330-Abstract-Conference.html)

**Inference entry** · Unverified

The official repository announces a future release. Its inspected revision contains a README only. Algorithm 2 is the paper procedure.

[README.md#L1-L4](https://github.com/zaixizhang/FlexSBDD/blob/92091f0630b16d4f0536476500b16a9906dbea36/README.md#L1-L4) · [Algorithm 2](https://proceedings.neurips.cc/paper_files/paper/2024/hash/60fb8cf8000f0386063fb24ead366330-Abstract-Conference.html)

**Model weights** · Unverified

No checkpoint is listed in the inspected repository.

[README.md#L1-L4](https://github.com/zaixizhang/FlexSBDD/blob/92091f0630b16d4f0536476500b16a9906dbea36/README.md#L1-L4)

**Dataset split** · Paper reports

CrossDocked2020 uses 100,000 training pairs and 100 test proteins. ApoBind matches and synthetic apo structures supply starting states. The holo structures originate in the benchmark.

[p. 6, dataset and Sec. 4.5](https://proceedings.neurips.cc/paper_files/paper/2024/hash/60fb8cf8000f0386063fb24ead366330-Abstract-Conference.html)

**Evaluation protocol** · Paper reports

Report mean and median for Vina Score, Vina Min and Vina Dock separately. These respectively score the generated pose, locally relax it and redock. Check the receptor used for each comparison.

[p. 6, metrics and Table 1](https://proceedings.neurips.cc/paper_files/paper/2024/hash/60fb8cf8000f0386063fb24ead366330-Abstract-Conference.html)


## funcbind-small

**[FuncBind · Small-molecule branch](https://qianrong0709.github.io/PocketLens/#/methods/funcbind?config=funcbind-small)** · [Original paper](https://arxiv.org/abs/2511.15906)

**Inference entry** · Code inspected

funcbind/sample_fb.py selects the small-molecule test loader with sample_fb_crossdocked.yaml (xdocked). The single-PDB example uses a separate configuration.

[funcbind/configs/sample_fb_crossdocked.yaml#L1-L22](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/configs/sample_fb_crossdocked.yaml#L1-L22) · [funcbind/sample_fb.py#L108-L118](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/sample_fb.py#L108-L118) · [README.md#L78-L88](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/README.md#L78-L88)

**Model weights** · File listed

Hugging Face lists nf_unified/model.pt and fb_unified/checkpoint.pth.tar. Both components are documented. The released data_test.pt is a dataset file.

[nf_unified and fb_unified directories](https://huggingface.co/mkirchmeyer/funcbind/tree/main) · [README.md#L73-L76](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/README.md#L73-L76)

**Dataset split** · Paper reports

The small-molecule benchmark reports 99,900 train, 100 validation and 100 test pairs. Preprocessing reads split_by_name.pt and exports train/test tensors. Check validation selection separately.

[p. 6, CrossDocked2020 experiments](https://arxiv.org/abs/2511.15906) · [funcbind/dataset/preprocess_crossdocked.py#L104-L115](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/dataset/preprocess_crossdocked.py#L104-L115)

**Evaluation protocol** · Paper reports

The small-molecule comparison distinguishes direct scoring, local relaxation and full redocking. Table 1 includes strain and clash metrics. Antibody and macrocycle results use different tasks.

[pp. 6–7, small-molecule metrics and Table 1](https://arxiv.org/abs/2511.15906)


## graphbp-atom

**[GraphBP · Atom placement in a specified site](https://qianrong0709.github.io/PocketLens/#/methods/graphbp?config=graphbp-atom)** · [Original paper](https://proceedings.mlr.press/v162/liu22m.html)

**Inference entry** · Code inspected

GraphBP/main_gen.py enables known_binding_site. Runner.generate reads the receptor and a ligand to define the site from its center. The default runner requires selected_test_targets.types.

[GraphBP/runner.py#L111-L162](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/runner.py#L111-L162) · [GraphBP/main_gen.py#L7-L31](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_gen.py#L7-L31)

**Model weights** · File listed

GraphBP/trained_model/model_33.pth is in the repository and main_gen.py requests epoch 33.

[GraphBP/trained_model/model_33.pth](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/trained_model/model_33.pth) · [GraphBP/main_gen.py#L22-L30](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_gen.py#L22-L30)

**Dataset split** · Partial evidence

CrossDocked2020 uses LiGAN-style train0/test0 files with a corrected training list. The selected_test_targets.types subset referenced by the runner was not located in the tree.

[README.md#L25-L35](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/README.md#L25-L35) · [GraphBP/runner.py#L111-L121](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/runner.py#L111-L121) · [p. 7, dataset and settings](https://proceedings.mlr.press/v162/liu22m.html)

**Evaluation protocol** · Paper reports

The paper applies UFF refinement, then Vina minimization and CNN scoring through Gnina. The provided generation script requests 100 molecules per input pair. main_eval.py alone does not establish replication of the external scorer.

[p. 7, evaluation metrics](https://proceedings.mlr.press/v162/liu22m.html) · [GraphBP/main_gen.py#L16-L31](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_gen.py#L16-L31) · [GraphBP/main_eval.py#L175-L190](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_eval.py#L175-L190)


## ipdiff-prior

**[IPDiff · Learned interaction prior](https://qianrong0709.github.io/PocketLens/#/methods/ipdiff?config=ipdiff-prior)** · [Original paper](https://openreview.net/forum?id=qH9nrMNTIW)

**Inference entry** · Code inspected

sample_split.py selects test indices from the training configuration and loads the diffusion network and a separate IPNet prior. The supplied training file contains machine-specific paths.

[sample_split.py#L144-L187](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/sample_split.py#L144-L187) · [configs/training.yml#L1-L6](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/configs/training.yml#L1-L6) · [README.md#L14-L29](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/README.md#L14-L29) · [configs/sampling.yml](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/configs/sampling.yml)

**Model weights** · File listed

The repository contains pretrained_models/ipnet and the linked author folder lists pretrained_ipdiff.pt. Both networks are required.

[pretrained_models/ipnet](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/pretrained_models/ipnet) · [IPDiff_pretrained_models, pretrained_ipdiff.pt](https://drive.google.com/drive/folders/1VaCvlRncFHQqvYV-FsUmxpoxIYRm2u_V) · [configs/sampling.yml#L1-L4](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/configs/sampling.yml#L1-L4)

**Dataset split** · Code inspected

The training configuration names CrossDocked v1.1 and crossdocked_pocket10_pose_split.pt. The README covers indices 0–99. Confirm the associated local data paths before use.

[configs/training.yml#L1-L5](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/configs/training.yml#L1-L5) · [README.md#L38-L48](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/README.md#L38-L48)

**Evaluation protocol** · Code inspected

eval_split.py defaults to vina_score. Scores and locally minimizes the generated pose. Of the two Vina branches, only vina_dock adds redocking. The evaluator sets exhaustiveness to 16 by default.

[eval_split.py#L115-L131](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/eval_split.py#L115-L131) · [eval_split.py#L46-L48](https://github.com/YangLing0818/IPDiff/blob/00ed07847976c4376e8b3cf7b5373ac81d399824/eval_split.py#L46-L48)


## irdiff-retrieval

**[IRDiff · Retrieved ligand references](https://qianrong0709.github.io/PocketLens/#/methods/irdiff?config=irdiff-retrieval)** · [Original paper](https://proceedings.mlr.press/v235/huang24ab.html)

**Inference entry** · Code inspected

sample_split.py indexes the test split and three retrieved ligands. Its default test_prompt_ligand_indices.pt differs from the shipped top3 filename. Verify the index path and associated training pool.

[sample_split.py#L175-L206](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/sample_split.py#L175-L206) · [sample_split.py#L140-L146](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/sample_split.py#L140-L146) · [src/test_prompt_ligand_indices_top3.pt](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/src/test_prompt_ligand_indices_top3.pt) · [configs/sampling.yml](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/configs/sampling.yml) · [p. 6, reference selection for generation](https://proceedings.mlr.press/v235/huang24ab.html)

**Model weights** · File listed

Both pretrained-IRDiff.pt and PMINet are listed. The sampling configuration points to the former.

[pretrained_models/pretrained-IRDiff.pt](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/pretrained_models/pretrained-IRDiff.pt) · [pretrained_models/PMINet](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/pretrained_models/PMINet) · [configs/sampling.yml#L1-L10](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/configs/sampling.yml#L1-L10)

**Dataset split** · Code inspected

CrossDocked v1.1 uses crossdocked_pocket10_pose_split.pt and separately indexed prompts. The paper uses 100 test proteins for generation. Its separate affinity task has a different split.

[configs/training.yml#L1-L9](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/configs/training.yml#L1-L9) · [p. 6, datasets for the two tasks](https://proceedings.mlr.press/v235/huang24ab.html)

**Evaluation protocol** · Code inspected

eval_split.py defaults to vina_dock. Scores and locally minimizes the generated pose. Of the two Vina branches, only vina_dock adds redocking. The evaluator sets exhaustiveness to 16 by default.

[eval_split.py#L115-L131](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/eval_split.py#L115-L131) · [eval_split.py#L45-L48](https://github.com/YangLing0818/IRDiff/blob/7d5c4e3fc6f75b8ae5d47f479a56d63e9cde7edf/eval_split.py#L45-L48)


## kgdiff-guided

**[KGDiff · Knowledge-guided diffusion](https://qianrong0709.github.io/PocketLens/#/methods/kgdiff?config=kgdiff-guided)** · [Original paper](https://doi.org/10.1093/bib/bbad435)

**Inference entry** · Code inspected

scripts/sample_diffusion.py selects a test complex using the dataset embedded in the checkpoint. The joint guidance example indexes CrossDocked. The separate extended-pocket script is outside this record.

[scripts/sample_diffusion.py#L190-L214](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/scripts/sample_diffusion.py#L190-L214) · [README.md#L63-L74](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/README.md#L63-L74) · [configs/sampling.yml#L1-L15](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/configs/sampling.yml#L1-L15) · [configs/sampling.yml](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/configs/sampling.yml)

**Model weights** · File listed

Zenodo lists logs_diffusion.zip. The sampling file names policy, value and joint checkpoints. Confirm the selected joint variant before comparison.

[Files, logs_diffusion.zip](https://zenodo.org/records/8419944) · [configs/sampling.yml#L1-L6](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/configs/sampling.yml#L1-L6)

**Dataset split** · Code inspected

The training file selects CrossDocked with crossdocked_pocket10_pose_split.pt. PDBbind2020 is a separate option. The sampler reloads checkpoint-specific data settings.

[configs/training.yml#L1-L5](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/configs/training.yml#L1-L5) · [scripts/sample_diffusion.py#L193-L205](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/scripts/sample_diffusion.py#L193-L205)

**Evaluation protocol** · Code inspected

scripts/evaluate_diffusion.py defaults to vina_dock. The sampling YAML sets 10 proposals, not a full study budget. Scores and locally minimizes the generated pose. Of the two Vina branches, only vina_dock adds redocking. The evaluator sets exhaustiveness to 16 by default.

[scripts/evaluate_diffusion.py#L126-L155](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/scripts/evaluate_diffusion.py#L126-L155) · [scripts/evaluate_diffusion.py#L53-L55](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/scripts/evaluate_diffusion.py#L53-L55) · [configs/sampling.yml#L9-L15](https://github.com/CMACH508/KGDiff/blob/ad893fc710f339b48d8c7e7fdc17f1038166bab8/configs/sampling.yml#L9-L15)


## lingo3dmol-tokens

**[Lingo3DMol · Contact-aware 3D tokens](https://qianrong0709.github.io/PocketLens/#/methods/lingo3dmol?config=lingo3dmol-tokens)** · [Original paper](https://doi.org/10.1038/s42256-023-00775-6)

**Inference entry** · Code inspected

run.sh launches inference/inference_avoid_clash.py with datasets/dude_files. Supply the unzipped DUD-E pockets, contact predictor and token generator.

[run.sh](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/run.sh) · [inference/inference_avoid_clash.py#L365-L379](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/inference/inference_avoid_clash.py#L365-L379) · [readme.md#L22-L37](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/readme.md#L22-L37)

**Model weights** · File listed

The author links for contact.pkl and gen_mol.pkl both returned HTTP 200 and binary file metadata (199,998,566 and 199,976,261 bytes). The README supplies checksums. File contents and checksums were not tested.

[checkpoint/readme.md](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/checkpoint/readme.md) · [inference/inference_avoid_clash.py#L367-L370](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/inference/inference_avoid_clash.py#L367-L370)

**Dataset split** · Paper reports

PDBbind 2020 fine-tuning excludes proteins above 30% similarity to DUD-E targets by MMseqs2. The retained set covers 9,024 PDB IDs. DUD-E is the evaluation set.

[Datasets and baselines](https://doi.org/10.1038/s42256-023-00775-6) · [datasets/dude_files](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/datasets/dude_files)

**Evaluation protocol** · Paper reports

Report Glide SP in-place, min-in-place and redocking separately. Compare conformational strain and recovery of known actives separately from docking.

[Evaluation metrics, binding pose evaluation and active recovery](https://doi.org/10.1038/s42256-023-00775-6)


## molcode-sbdd

**[MolCode · Joint topology and coordinates](https://qianrong0709.github.io/PocketLens/#/methods/molcode?config=molcode-sbdd)** · [Original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10411624/)

**Inference entry** · Unverified

main_gen.py exposes unconditional sampling parameters. Its CLI has no verified protein-pocket input. The published SBDD experiment is retained at paper level.

[main_gen.py#L35-L48](https://github.com/zaixizhang/MolCode/blob/a18c13e698f5d4a09c02e6db709ed30694d23268/main_gen.py#L35-L48) · [README.md#L19-L24](https://github.com/zaixizhang/MolCode/blob/a18c13e698f5d4a09c02e6db709ed30694d23268/README.md#L19-L24)

**Model weights** · Unverified

A CrossDocked dataset link was found, but a checkpoint specifically for pocket-conditioned generation was not identified.

[README.md#L19-L24](https://github.com/zaixizhang/MolCode/blob/a18c13e698f5d4a09c02e6db709ed30694d23268/README.md#L19-L24) · [Inspected repository files](https://github.com/zaixizhang/MolCode/tree/a18c13e698f5d4a09c02e6db709ed30694d23268)

**Dataset split** · Paper reports

The SBDD experiment selects 100,000 training pairs and 100 test proteins from separate sequence clusters in CrossDocked2020. The repository QM9 split belongs to another experiment.

[Structure-based drug design experiment and Methods, data preprocessing](https://arxiv.org/pdf/2304.12436) · [README.md#L19-L24](https://github.com/zaixizhang/MolCode/blob/a18c13e698f5d4a09c02e6db709ed30694d23268/README.md#L19-L24)

**Evaluation protocol** · Paper reports

The paper computes the reported Vina Score with QVina and uses RDKit for chemical metrics. Keep it separate from fixed-pose Vina scoring.

[p. 5, structure-based drug design evaluation](https://arxiv.org/pdf/2304.12436)


## neat-pocket-atom

**[NEAT-POCKET · Hydrogen-aware atom generation](https://qianrong0709.github.io/PocketLens/#/methods/neat-pocket?config=neat-pocket-atom)** · [Original paper](https://arxiv.org/abs/2609.05097)

**Inference entry** · Code inspected

scripts/generation_from_pdb.py reads a protein and a reference ligand for site definition and centering. The provided configuration selects SPINDR and leaves fragment_path empty.

[scripts/generation_from_pdb.py#L670-L695](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/generation_from_pdb.py#L670-L695) · [scripts/config_files/config_generation_from_pdb.yaml#L1-L18](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/config_files/config_generation_from_pdb.yaml#L1-L18)

**Model weights** · File listed

Figshare lists trained_models.zip separately from generated_data.zip. The default configuration selects the SPINDR generator and a bond predictor. The archive inventory does not validate either model.

[Figshare record 33426877, trained_models.zip](https://doi.org/10.6084/m9.figshare.33426877) · [scripts/config_files/config_generation_from_pdb.yaml#L8-L18](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/config_files/config_generation_from_pdb.yaml#L8-L18) · [README.md#L47-L53](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/README.md#L47-L53)

**Dataset split** · Paper reports

After filtering, SPINDR contains 35,333 / 68 / 223 training, validation and test pairs. CrossDocked contains 94,981 / 5,000 / 100. Keep the matching model and vocabulary together.

[Section 4.1, SPINDR and CrossDocked](https://arxiv.org/abs/2609.05097) · [scripts/config_files/config_generation_from_pdb.yaml#L7-L10](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/config_files/config_generation_from_pdb.yaml#L7-L10)

**Evaluation protocol** · Paper reports

Gnina v1.1 gives Vina scores before and after local minimization. The paper separately measures strain and clashes with PoseCheck. Explicit hydrogens affect the comparisons.

[p. 7, metrics and supplementary evaluation](https://arxiv.org/abs/2609.05097) · [scripts/config_files/config_evaluation.yaml#L1-L14](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/config_files/config_evaluation.yaml#L1-L14)


## tagmol-guided

**[TAGMol · Multiple objective guidance](https://qianrong0709.github.io/PocketLens/#/methods/tagmol?config=tagmol-guided)** · [Original paper](https://arxiv.org/abs/2406.01650)

**Inference entry** · Code inspected

scripts/sample_multi_guided_diffusion.py selects a test example and loads a diffusion backbone plus objective-specific guide checkpoints. The example combines QED, SA and binding affinity.

[scripts/sample_multi_guided_diffusion.py#L173-L217](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/scripts/sample_multi_guided_diffusion.py#L173-L217) · [configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml#L1-L30](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml#L1-L30) · [README.md#L90-L98](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/README.md#L90-L98) · [configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml)

**Model weights** · Author documentation

The authors link one folder for the backbone and guide models. The YAML specifies distinct checkpoints. The hosted file list could not be independently confirmed.

[README.md#L40-L42](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/README.md#L40-L42) · [configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml#L1-L24](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml#L1-L24)

**Dataset split** · Code inspected

CrossDocked v1.1 uses crossdocked_pocket10_pose_split.pt. The documented multi-guide batch covers test indices 0–99.

[configs/training.yml#L1-L5](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/configs/training.yml#L1-L5) · [README.md#L90-L98](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/README.md#L90-L98) · [Experimental setup and evaluation](https://arxiv.org/abs/2406.01650)

**Evaluation protocol** · Code inspected

The README explicitly selects vina_score, producing raw and locally minimized results. Redocking requires vina_dock. The script does not set a default for the mode. The evaluator sets exhaustiveness to 16 by default.

[scripts/evaluate_diffusion.py#L108-L125](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/scripts/evaluate_diffusion.py#L108-L125) · [scripts/evaluate_diffusion.py#L44-L46](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/scripts/evaluate_diffusion.py#L44-L46) · [README.md#L127-L132](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/README.md#L127-L132)


## wang-ed-experimental

**[Wang et al. (2022) · Experimental pocket density](https://qianrong0709.github.io/PocketLens/#/methods/wang-ed?config=wang-ed-experimental)** · [Original paper](https://doi.org/10.1038/s41598-022-19363-6)

**Inference entry** · By request

The paper offers partial code on reasonable request and describes an academic web service. No local inference script was verified.

[Data availability](https://doi.org/10.1038/s41598-022-19363-6)

**Model weights** · Unverified

No public trained checkpoint identified in the availability statement. A service is not a weight release.

[Data availability](https://doi.org/10.1038/s41598-022-19363-6)

**Dataset split** · Partial evidence

The density stage uses 27,006 ligand–protein pairs from 12,905 PDBbind complexes and a pocket-similarity split. Exact membership files and stage-by-stage holdouts were not verified.

[Methods, filler electron density model training and pocket classification](https://doi.org/10.1038/s41598-022-19363-6)

**Evaluation protocol** · Paper reports

For the HPK1 case the authors score 10,000 randomly selected low-similarity proposals using Glide minimization and scoring. This is a case study, not a full redocking benchmark.

[HPK1 case, binding mode analysis](https://doi.org/10.1038/s41598-022-19363-6)
