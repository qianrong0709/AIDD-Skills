# PocketLens reproducibility notes

[All 74 configurations](https://qianrong0709.github.io/PocketLens/#/methods?audit=Reviewed) · [Method index](method-index.md) · [Offline data](atlas.json) · Updated 2026-12-24

Start with the configuration that matches your files. A method can have several entry points with different inputs. Follow the source links to check a specific script, release, dataset partition or scoring procedure.

## Coverage

| Evidence | Entry | Weights | Split | Evaluation |
|---|---:|---:|---:|---:|
| Code inspected | 66 | — | 60 | 57 |
| File listed | — | 56 | — | — |
| Paper reports | — | — | 7 | 14 |
| Author documentation | — | 2 | — | — |
| Partial evidence | — | 2 | 6 | 3 |
| Unverified | 7 | 14 | 1 | — |
| By request | 1 | — | — | — |

[45 configurations](https://qianrong0709.github.io/PocketLens/#/methods?entry=Code+inspected&weights=File+listed&split=Code+inspected&protocol=Code+inspected) have inspectable code for inference, partitioning or split selection, and evaluation, plus a listed checkpoint or archive. Separate configurations can share the same files.

Code inspection describes the referenced implementation, which can differ from a paper or README. A file listing establishes that a file or archive was visible. We did not load checkpoints, reconstruct split membership, run external models or reproduce benchmark scores.

The 2026-12-24 review revisited 38 configurations. It resolved 18 of 75 missing items across six split selectors and twelve evaluation procedures. [View remaining gaps](https://qianrong0709.github.io/PocketLens/#/methods?gap=Any+gap). Each section gives its last inspection date.

## Evidence gaps

**38 个配置逐项复查 · 2026-12-24**

上轮的 75 项缺口中，本次补到 6 项划分及 12 项评估的直接证据。9 个配置达到四项标准，另有 [29 个配置仍缺 57 项证据](https://qianrong0709.github.io/PocketLens/#/methods?gap=Any+gap)。点击配置名可查看原文、代码行和文件目录。

入口、划分和评估要求能定位该配置的代码，权重要求看到匹配的文件或压缩包清单。划分可以是读取分区的代码。评估可以是有效率等具体指标，表中另列仍未核实的论文指标。四项都有依据也不代表已运行模型或复现论文数值。

| 配置 | 上轮缺项 | 仍缺 | 已查到的依据和仍需确认的细节 |
|---|---|---|---|
| [funcbind-small](#funcbind-small) | 划分、评估 | — | 查到划分脚本及 Vina 三种模式。验证集取打乱后的末 100 条，重对接的异常值处理与前两项不同。 |
| [neat-pocket-atom](#neat-pocket-atom) | 划分、评估 | — | 查到 SPINDR 分区读取和 Gnina 原位评分、局部最小化代码。未核对过滤后的全部样本 ID。 |
| [pocketflow-denovo](#pocketflow-denovo) | 划分、评估 | — | 查到微调集留出 100 条作验证及有效率、唯一率代码。独立测试集成员和对接流程仍待确认。 |
| [epmolgen-electrostatics](#epmolgen-electrostatics) | 划分、评估 | — | 查到微调集留出 100 条作验证及有效率、唯一率代码。十靶点 ChemScore 仍只有论文依据。 |
| [flag-motifs](#flag-motifs) | 划分 | — | 确认采样按 test 名单取样并跳过无法映射的名称。训练和采样指向不同数据目录，不能据此认定两者样本一致。 |
| [cbyg-properties](#cbyg-properties) | 评估 | — | 查到补充包的 Vina 分支。默认 10 次与论文 100 次有差别，SMINA 和 GNINA 仍需另核。 |
| [diffint-hbond](#diffint-hbond) | 评估 | — | 确认按截断前的全部批次统计有效率。93 个口袋的氢键恢复率仍缺对应实现。 |
| [diffpharma-constraints](#diffpharma-constraints) | 评估 | — | 确认按截断前的全部批次统计有效率。残基相互作用余弦相似度和重对接仍待核实。 |
| [yueldesign-joint](#yueldesign-joint) | 评估 | — | 确认连通性、环大小及凯库勒化检查，统计含重试。结构相似性与 CDK2 对接仍缺对应脚本。 |
| [d3fg-groups](#d3fg-groups) | 权重、评估 | 权重 | 原始压缩包中已定位评估脚本，默认模式名与重对接分支不一致。CBGBench 两阶段文件均可见，原版模型和尺寸预测器仍待核对。 |
| [diffbp-joint](#diffbp-joint) | 权重、评估 | 权重 | 查到 CBGBench 的 Vina 三种模式。权重目录未见 DiffBP 文件，论文的 Gnina CNN 分数须单独看待。 |
| [targetdiff-pocket](#targetdiff-pocket) | 权重 | 权重 | 原仓库所需 pretrained_diffusion.pt 的目录未核实。CBGBench 同名方法的文件不能直接替代。 |
| [pilot-base](#pilot-base) | 权重 | 权重 | 作者 README 仍保留占位文字，未找到基础生成器的权重清单。 |
| [pilot-guided](#pilot-guided) | 权重 | 权重 | 还缺与该版本匹配的生成器及引导预测器文件清单。 |
| [pidiff-denovo](#pidiff-denovo) | 权重 | 权重 | 配置指向本地日志目录，已提供的对接结果文件无法充当生成器权重。 |
| [binddm-context](#binddm-context) | 权重 | 权重 | 配置中只有检查点目录占位符，未能核实训练完成的文件。 |
| [tagmol-guided](#tagmol-guided) | 权重 | 权重 | 共享链接曾有访问失败报告，未核实主模型及各引导模型的文件清单。 |
| [pmdm-lead](#pmdm-lead) | 划分、评估 | 划分 | 查到 SA、QED 代码。文档示例为 2VUK，脚本默认为 4yhj，缺先导优化研究对应的样本名单。 |
| [graphbp-atom](#graphbp-atom) | 划分、评估 | 划分 | 查到成键后、UFF 前的有效性统计。缺 selected_test_targets.types 子集，后续 Gnina 评分只有论文依据。 |
| [topmt-mapping](#topmt-mapping) | 划分 | 划分 | 训练加载器会打乱输入文件，未找到拓扑映射任务的训练、验证和测试名单。 |
| [topmt-scaffold](#topmt-scaffold) | 划分 | 划分 | 缺骨架任务对应的分区清单，拓扑训练与原子类型分配使用的数据需分别追溯。 |
| [fraggen-dihedral](#fraggen-dihedral) | 评估 | 评估 | 共享采样器会过滤重复和断连结果，尚无二面角版本对应的 Vina 模式及指标聚合代码。 |
| [fraggen-geomgnn](#fraggen-geomgnn) | 评估 | 评估 | 缺笛卡尔坐标版本的评估入口，未确认其姿势处理方式和分母。 |
| [fraggen-geomopt](#fraggen-geomopt) | 评估 | 评估 | 缺几何优化版本的独立评估记录，不能从版本名推断 Vina 也做了最小化。 |
| [autofragdiff-scaffold](#autofragdiff-scaffold) | 评估 | 评估 | 当前脚本中拒绝采样开关只触发提示，未见骨架子集如何调用最终 QVina2 评估。 |
| [lingo3dmol-tokens](#lingo3dmol-tokens) | 划分、评估 | 评估 | 查到 101 条 DUD-E 测试路径。仍缺 Glide SP 三种模式脚本，训练集排除名单也未重建。 |
| [voxbind-denovo](#voxbind-denovo) | 权重、评估 | 权重、评估 | 作者曾说明权重尚未获准公开。文件示例仅统计去重结果，缺对应的 CrossDocked 评估脚本。 |
| [voxbind-seed](#voxbind-seed) | 权重、评估 | 权重、评估 | 缺可核实的权重及 6AU3 配体初始化示例的独立评估流程。 |
| [ed2mol-density](#ed2mol-density) | 划分、评估 | 划分、评估 | 缺不同训练阶段分区和 SMINA 评估脚本。生成中的密度匹配分数用途不同。 |
| [edmolgpt-calculated](#edmolgpt-calculated) | 划分、评估 | 划分、评估 | 输入目录未标明 101 个 CalED 受体的归属。还缺 ECFP4 恢复率和 Glide SP 脚本。 |
| [sculptdrug-denovo](#sculptdrug-denovo) | 入口、权重、划分、评估 | 入口、权重、划分、评估 | 仓库有生成结果和汇总日志，缺生成入口、权重、精确划分和生成日志的评估脚本。 |
| [wang-ed-experimental](#wang-ed-experimental) | 入口、权重、划分、评估 | 入口、权重、划分、评估 | 部分代码需向作者申请。尚缺可核实的入口、权重、阶段划分和 HPK1 评估代码。 |
| [flexsbdd-apo](#flexsbdd-apo) | 入口、权重、划分、评估 | 入口、权重、划分、评估 | 作者仓库目前仅见发布预告，缺可执行入口、权重、apo 配对名单和三种对接模式实现。 |
| [dynamicflow-apo-like](#dynamicflow-apo-like) | 入口、权重、划分、评估 | 入口、权重、划分、评估 | 论文报告 50 个复合物并排除 6SD9，缺入口、权重、测试名单和逐靶点择优脚本。 |
| [molcode-sbdd](#molcode-sbdd) | 入口、权重、划分、评估 | 入口、权重、划分、评估 | 现有无条件采样入口无法核实口袋任务。缺该任务的入口、权重、CrossDocked 划分和 QVina 评估。 |
| [decode-position](#decode-position) | 入口、权重、划分、评估 | 入口、权重、划分、评估 | 尚未定位该版本的作者实现。缺入口、权重、分区和三种 Vina 模式，不能直接沿用基础模型。 |
| [diffdecip-scaffold](#diffdecip-scaffold) | 入口、权重、划分、评估 | 入口、权重、划分、评估 | 论文给出 76,370 个训练元组和 49 个测试元组。缺入口、权重、元组索引及保守性子集评估代码。 |
| [difffbdd-fragments](#difffbdd-fragments) | 入口、权重、划分、评估 | 入口、权重、划分、评估 | 论文指定的 GitHub 路径未能访问。入口、权重、划分和计分流程均待确认。 |

Each row links to the sources below. A verified evaluation may cover only chemical validity or other explicitly named metrics. A known split selector does not certify the exact examples or exclude leakage.

## Evidence by configuration

| Configuration | Entry | Weights | Split | Evaluation |
|---|---|---|---|---|
| [3D-Generative-SBDD · Coordinate-defined site](#ar-box) | Code inspected | File listed | Code inspected | Code inspected |
| [3DSMILES-GPT · Surface-token example](#smiles3d-surface) | Code inspected | File listed | Code inspected | Code inspected |
| [Apo2Mol · Pocket extraction from apo–holo pair](#apo2mol-pair) | Code inspected | File listed | Code inspected | Code inspected |
| [Apo2Mol · Prepared apo pocket](#apo2mol-prepared) | Code inspected | File listed | Code inspected | Code inspected |
| [AutoFragDiff · Detector-selected pocket](#autofragdiff-pocket) | Code inspected | File listed | Code inspected | Code inspected |
| [AutoFragDiff · Scaffold extension from the test ligand](#autofragdiff-scaffold) | Code inspected | File listed | Code inspected | Partial evidence |
| [BInD · Predefined receptor file](#bind-pocket) | Code inspected | File listed | Code inspected | Code inspected |
| [BInD · Reference-selected site](#bind-ref) | Code inspected | File listed | Code inspected | Code inspected |
| [BindDM · Binding subcomplex selection](#binddm-context) | Code inspected | Unverified | Code inspected | Code inspected |
| [CByG · Property gradient integration](#cbyg-properties) | Code inspected | File listed | Code inspected | Code inspected |
| [conDitar-dev · Developability-aware generation](#conditar-properties) | Code inspected | File listed | Code inspected | Code inspected |
| [D3FG · Functional-group construction](#d3fg-groups) | Code inspected | Partial evidence | Code inspected | Code inspected |
| [DeCoDe · Position and conformation factors](#decode-position) | Unverified | Unverified | Paper reports | Paper reports |
| [DecompDiff · External beta priors](#decompdiff-beta) | Code inspected | File listed | Code inspected | Code inspected |
| [DecompDiff · Reference decomposition](#decompdiff-ref) | Code inspected | File listed | Code inspected | Code inspected |
| [DecompOpt · Local molecular optimization](#decompopt-local) | Code inspected | File listed | Code inspected | Code inspected |
| [DeepICL · Heuristic interactions without a reference ligand](#deepicl-heuristic) | Code inspected | File listed | Code inspected | Code inspected |
| [DiffBP · Joint ligand atom generation](#diffbp-joint) | Code inspected | Partial evidence | Code inspected | Code inspected |
| [DiffDecip · Scaffold decoration](#diffdecip-scaffold) | Unverified | Unverified | Paper reports | Paper reports |
| [DiffFBDD · Pocket-conditioned fragment generation](#difffbdd-fragments) | Unverified | Unverified | Unverified | Partial evidence |
| [DiffGui · Prepared pocket mode](#diffgui-pocket) | Code inspected | File listed | Code inspected | Code inspected |
| [DiffInt · Specified hydrogen bonds](#diffint-hbond) | Code inspected | File listed | Code inspected | Code inspected |
| [DiffLinker · Linker between supplied fragments](#difflinker-full) | Code inspected | File listed | Code inspected | Code inspected |
| [DiffPharma · Interaction constraints](#diffpharma-constraints) | Code inspected | File listed | Code inspected | Code inspected |
| [DiffSBDD · Conditional full atom / reference-defined pocket](#diffsbdd-ref) | Code inspected | File listed | Code inspected | Code inspected |
| [DiffSBDD · Conditional full atom / residue-defined pocket](#diffsbdd-residues) | Code inspected | File listed | Code inspected | Code inspected |
| [DrugGPS · Motif-based / subpocket prototypes](#druggps-motif) | Code inspected | File listed | Code inspected | Code inspected |
| [DynamicFlow · Predicted apo-like starting pocket](#dynamicflow-apo-like) | Unverified | Unverified | Paper reports | Paper reports |
| [ED2Mol · Predicted density and fragment extension](#ed2mol-density) | Code inspected | File listed | Partial evidence | Paper reports |
| [EDMolGPT · Holo-filler density with reference cues](#edmolgpt-calculated) | Code inspected | File listed | Paper reports | Paper reports |
| [EPMolGen · Pocket with topology](#epmolgen-electrostatics) | Code inspected | File listed | Code inspected | Code inspected |
| [FLAG · Sequential motif construction](#flag-motifs) | Code inspected | File listed | Code inspected | Code inspected |
| [FlexSBDD · Local protein adjustment](#flexsbdd-apo) | Unverified | Unverified | Paper reports | Paper reports |
| [FLOWR · Full protein file and ligand-defined crop](#flowr-pdb) | Code inspected | File listed | Code inspected | Code inspected |
| [FLOWR · Prepared pocket file](#flowr-pocket) | Code inspected | File listed | Code inspected | Code inspected |
| [FragGen · Dihedral prediction variant](#fraggen-dihedral) | Code inspected | File listed | Code inspected | Paper reports |
| [FragGen · GeomGNN variant](#fraggen-geomgnn) | Code inspected | File listed | Code inspected | Paper reports |
| [FragGen · GeomOPT variant](#fraggen-geomopt) | Code inspected | File listed | Code inspected | Paper reports |
| [FuncBind · Small-molecule branch](#funcbind-small) | Code inspected | File listed | Code inspected | Code inspected |
| [GraphBP · Atom placement in a specified site](#graphbp-atom) | Code inspected | File listed | Partial evidence | Code inspected |
| [IPDiff · Learned interaction prior](#ipdiff-prior) | Code inspected | File listed | Code inspected | Code inspected |
| [IRDiff · Retrieved ligand references](#irdiff-retrieval) | Code inspected | File listed | Code inspected | Code inspected |
| [KGDiff · Knowledge-guided diffusion](#kgdiff-guided) | Code inspected | File listed | Code inspected | Code inspected |
| [LiGAN · Prior sampling in a receptor grid](#ligan-prior) | Code inspected | File listed | Code inspected | Code inspected |
| [Lingo3DMol · Contact-aware 3D tokens](#lingo3dmol-tokens) | Code inspected | File listed | Code inspected | Paper reports |
| [MolCode · Joint topology and coordinates](#molcode-sbdd) | Unverified | Unverified | Paper reports | Paper reports |
| [MolCRAFT · Whole PDB + SDF wrapper](#molcraft-pdb) | Code inspected | File listed | Code inspected | Code inspected |
| [NEAT-POCKET · Hydrogen-aware atom generation](#neat-pocket-atom) | Code inspected | File listed | Code inspected | Code inspected |
| [NucleusDiff · Prepared pocket with manifold constraints](#nucleusdiff-pocket) | Code inspected | File listed | Code inspected | Code inspected |
| [OMTRA · Pocket center](#omtra-center) | Code inspected | File listed | Code inspected | Code inspected |
| [OMTRA · Reference ligand](#omtra-ref) | Code inspected | File listed | Code inspected | Code inspected |
| [OMTRA · Specified residues](#omtra-residues) | Code inspected | File listed | Code inspected | Code inspected |
| [PAFlow · Supplied volume and area](#paflow-volume) | Code inspected | File listed | Code inspected | Code inspected |
| [PIDiff · Physics-informed generation](#pidiff-denovo) | Code inspected | Unverified | Code inspected | Code inspected |
| [PILOT · Pocket-conditioned / unguided](#pilot-base) | Code inspected | Unverified | Code inspected | Code inspected |
| [PILOT · Multi-objective guidance](#pilot-guided) | Code inspected | Unverified | Code inspected | Code inspected |
| [PMDM · De novo / dual diffusion](#pmdm-denovo) | Code inspected | File listed | Code inspected | Code inspected |
| [PMDM · Lead optimization / seed fragment](#pmdm-lead) | Code inspected | File listed | Partial evidence | Code inspected |
| [Pocket2Mol · De novo / atom growth](#pocket2mol-denovo) | Code inspected | File listed | Code inspected | Code inspected |
| [PocketFlow · De novo / knowledge-guided flow](#pocketflow-denovo) | Code inspected | File listed | Code inspected | Code inspected |
| [PocketXMol · Coordinate-defined pocket](#pocketxmol-center) | Code inspected | File listed | Code inspected | Code inspected |
| [PocketXMol · Ligand-defined pocket](#pocketxmol-ref) | Code inspected | File listed | Code inspected | Code inspected |
| [ResGen · De novo / multiscale](#resgen-denovo) | Code inspected | File listed | Code inspected | Code inspected |
| [SculptDrug · De novo / spatial boundaries](#sculptdrug-denovo) | Unverified | Unverified | Paper reports | Paper reports |
| [SeFMol · RL-steered semi-flexible ligand](#sefmol-rl) | Code inspected | File listed | Code inspected | Code inspected |
| [SurfGen · Prepared pocket surface](#surfgen-mesh) | Code inspected | File listed | Code inspected | Code inspected |
| [TAGMol · Multiple objective guidance](#tagmol-guided) | Code inspected | Author documentation | Code inspected | Code inspected |
| [TargetDiff · Prepared pocket with supplied sampling.yml](#targetdiff-pocket) | Code inspected | Author documentation | Code inspected | Code inspected |
| [TopMT-GAN · Pocket mapping](#topmt-mapping) | Code inspected | File listed | Partial evidence | Code inspected |
| [TopMT-GAN · Scaffold hopping](#topmt-scaffold) | Code inspected | File listed | Partial evidence | Code inspected |
| [VoxBind · De novo / walk-jump](#voxbind-denovo) | Code inspected | Unverified | Code inspected | Paper reports |
| [VoxBind · Ligand-initialized Langevin chain](#voxbind-seed) | Code inspected | Unverified | Code inspected | Partial evidence |
| [Wang et al. (2022) · Experimental pocket density](#wang-ed-experimental) | By request | Unverified | Partial evidence | Paper reports |
| [YuelDesign · Joint protein–ligand diffusion](#yueldesign-joint) | Code inspected | File listed | Code inspected | Code inspected |

## ar-box

**[3D-Generative-SBDD · Coordinate-defined site](https://qianrong0709.github.io/PocketLens/#/methods/ar?config=ar-box)** · [Original paper](https://proceedings.neurips.cc/paper/2021/hash/314450613369e0ee72d0da7f6fee773c-Abstract.html) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_for_pdb.py crops atoms using an explicit three-coordinate center and a box length. A receptor file by itself does not locate this site.

[sample_for_pdb.py#L14-L46](https://github.com/luost26/3D-Generative-SBDD/blob/ba6094aedf5eeb0bbf8bf4e08081d05ace7ebe84/sample_for_pdb.py#L14-L46) · [sample_for_pdb.py#L68-L76](https://github.com/luost26/3D-Generative-SBDD/blob/ba6094aedf5eeb0bbf8bf4e08081d05ace7ebe84/sample_for_pdb.py#L68-L76) · [sample_for_pdb.py#L105-L109](https://github.com/luost26/3D-Generative-SBDD/blob/ba6094aedf5eeb0bbf8bf4e08081d05ace7ebe84/sample_for_pdb.py#L105-L109)

**Model weights** · File listed

The official folder lists both main_model.pt and frontier_model.pt. The sample configuration requests both.

[pretrained folder](https://drive.google.com/drive/folders/1_msEAkJhOT3GomNulyepPzJnUCnxfH2L) · [pretrained/README.md](https://github.com/luost26/3D-Generative-SBDD/blob/ba6094aedf5eeb0bbf8bf4e08081d05ace7ebe84/pretrained/README.md) · [configs/sample_for_pdb.yml#L1-L6](https://github.com/luost26/3D-Generative-SBDD/blob/ba6094aedf5eeb0bbf8bf4e08081d05ace7ebe84/configs/sample_for_pdb.yml#L1-L6)

**Dataset split** · Code inspected

The main model training configuration selects the processed pocket10 dataset and split_by_name.pt. The custom box example has no partition check.

[configs/train_main_model.yml#L52-L56](https://github.com/luost26/3D-Generative-SBDD/blob/ba6094aedf5eeb0bbf8bf4e08081d05ace7ebe84/configs/train_main_model.yml#L52-L56) · [sample_for_pdb.py#L105-L109](https://github.com/luost26/3D-Generative-SBDD/blob/ba6094aedf5eeb0bbf8bf4e08081d05ace7ebe84/sample_for_pdb.py#L105-L109)

**Evaluation protocol** · Code inspected

The QVina helper calls qvina2.1 with default exhaustiveness 16. This is an explicit docking search.

[utils/docking.py#L117-L141](https://github.com/luost26/3D-Generative-SBDD/blob/ba6094aedf5eeb0bbf8bf4e08081d05ace7ebe84/utils/docking.py#L117-L141)


## smiles3d-surface

**[3DSMILES-GPT · Surface-token example](https://qianrong0709.github.io/PocketLens/#/methods/smiles3d?config=smiles3d-surface)** · [Original paper](https://doi.org/10.1039/D4SC06864E) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_from_ligand_msms.py forwards the receptor and SDF paths into eval_main with surface processing enabled. It also reads the benchmark partition in custom mode.

[sample_from_ligand_msms.py#L440-L466](https://github.com/ashipiling/GPT_3DSMILES/blob/d1c1f958ac7b45ca5d8200df42165c6457358065/sample_from_ligand_msms.py#L440-L466) · [sample_from_ligand_msms.py#L469-L491](https://github.com/ashipiling/GPT_3DSMILES/blob/d1c1f958ac7b45ca5d8200df42165c6457358065/sample_from_ligand_msms.py#L469-L491) · [README.md#L35-L38](https://github.com/ashipiling/GPT_3DSMILES/blob/d1c1f958ac7b45ca5d8200df42165c6457358065/README.md#L35-L38)

**Model weights** · File listed

The linked pretrain_with_outer_anchor_point_copy.zip matches the checkpoint directory expected by the MSMS example. The internal model and tokenizer files were not loaded.

[Author checkpoint ZIP](https://drive.google.com/file/d/11iB2MBK4CRC7XIZqVwN0AXZR_RV3tf30/view) · [sample_from_ligand_msms.py#L446-L455](https://github.com/ashipiling/GPT_3DSMILES/blob/d1c1f958ac7b45ca5d8200df42165c6457358065/sample_from_ligand_msms.py#L446-L455) · [README.md#L18-L22](https://github.com/ashipiling/GPT_3DSMILES/blob/d1c1f958ac7b45ca5d8200df42165c6457358065/README.md#L18-L22)

**Dataset split** · Code inspected

The script reads the first 100 test records from split_by_name.pt by default. With a supplied pocket it limits the list to one record. The variable val_path_list actually indexes test.

[sample_from_ligand_msms.py#L455-L479](https://github.com/ashipiling/GPT_3DSMILES/blob/d1c1f958ac7b45ca5d8200df42165c6457358065/sample_from_ligand_msms.py#L455-L479) · [data/split_by_name.pt](https://github.com/ashipiling/GPT_3DSMILES/blob/d1c1f958ac7b45ca5d8200df42165c6457358065/data/split_by_name.pt)

**Evaluation protocol** · Code inspected

Vscore_Reward obtains a score on the input pose and a locally minimized score. The helper does not identify a full redocking search.

[scripts/vinascore.py#L92-L112](https://github.com/ashipiling/GPT_3DSMILES/blob/d1c1f958ac7b45ca5d8200df42165c6457358065/scripts/vinascore.py#L92-L112) · [sample_from_ligand_msms.py#L199-L206](https://github.com/ashipiling/GPT_3DSMILES/blob/d1c1f958ac7b45ca5d8200df42165c6457358065/sample_from_ligand_msms.py#L199-L206)


## apo2mol-pair

**[Apo2Mol · Pocket extraction from apo–holo pair](https://qianrong0709.github.io/PocketLens/#/methods/apo2mol?config=apo2mol-pair)** · [Original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13152035/) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_custom_complex.py maps a site from apo and holo PDBs plus the ligand, then passes the supplied atom count to the sampler.

[sample_custom_complex.py#L319-L356](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/sample_custom_complex.py#L319-L356) · [sample_custom_pocket.py#L698-L705](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/sample_custom_pocket.py#L698-L705)

**Model weights** · File listed

The repository lists apo2mol_checkpoint.ckpt at the sampling path. The training YAML also references PMINet. Its separate availability was not established.

[apo2mol_dataset/apo2mol_checkpoint.ckpt](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/apo2mol_dataset/apo2mol_checkpoint.ckpt) · [configs/sampling.yaml#L1-L2](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/configs/sampling.yaml#L1-L2) · [configs/training.yaml#L1-L14](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/configs/training.yaml#L1-L14)

**Dataset split** · Code inspected

The dataset configuration identifies split_druglike.pt. sample_split.py selects the test subset. The two custom wrappers do not enforce this partition.

[configs/training.yaml#L1-L6](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/configs/training.yaml#L1-L6) · [sample_split.py#L289-L299](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/sample_split.py#L289-L299) · [README.md#L43-L59](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/README.md#L43-L59)

**Evaluation protocol** · Code inspected

eval_split.py defaults to vina_score but the score_only line is commented out. It runs minimize. Only vina_dock adds redocking. QVina is a separate option.

[eval_split.py#L48-L55](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/eval_split.py#L48-L55) · [eval_split.py#L166-L173](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/eval_split.py#L166-L173) · [eval_split.py#L201-L225](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/eval_split.py#L201-L225)


## apo2mol-prepared

**[Apo2Mol · Prepared apo pocket](https://qianrong0709.github.io/PocketLens/#/methods/apo2mol?config=apo2mol-prepared)** · [Original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13152035/) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_custom_pocket.py requires a prepared apo pocket and an explicit ligand atom count. The pocket location has already been chosen.

[sample_custom_pocket.py#L747-L762](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/sample_custom_pocket.py#L747-L762) · [sample_custom_pocket.py#L698-L705](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/sample_custom_pocket.py#L698-L705)

**Model weights** · File listed

The repository lists apo2mol_checkpoint.ckpt at the sampling path. The training YAML also references PMINet. Its separate availability was not established.

[apo2mol_dataset/apo2mol_checkpoint.ckpt](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/apo2mol_dataset/apo2mol_checkpoint.ckpt) · [configs/sampling.yaml#L1-L2](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/configs/sampling.yaml#L1-L2) · [configs/training.yaml#L1-L14](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/configs/training.yaml#L1-L14)

**Dataset split** · Code inspected

The dataset configuration identifies split_druglike.pt. sample_split.py selects the test subset. The two custom wrappers do not enforce this partition.

[configs/training.yaml#L1-L6](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/configs/training.yaml#L1-L6) · [sample_split.py#L289-L299](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/sample_split.py#L289-L299) · [README.md#L43-L59](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/README.md#L43-L59)

**Evaluation protocol** · Code inspected

eval_split.py defaults to vina_score but the score_only line is commented out. It runs minimize. Only vina_dock adds redocking. QVina is a separate option.

[eval_split.py#L48-L55](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/eval_split.py#L48-L55) · [eval_split.py#L166-L173](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/eval_split.py#L166-L173) · [eval_split.py#L201-L225](https://github.com/AIDD-LiLab/Apo2Mol/blob/549be4f0273179ebfe9d8a12b60ab02bd2c85b9c/eval_split.py#L201-L225)


## autofragdiff-pocket

**[AutoFragDiff · Detector-selected pocket](https://qianrong0709.github.io/PocketLens/#/methods/autofragdiff?config=autofragdiff-pocket)** · [Original paper](https://arxiv.org/abs/2401.05370) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_from_pocket.py uses the protein and a numbered fpocket site to select a vertex PQR file. Site choice is an explicit input.

[sample_from_pocket.py#L37-L52](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/sample_from_pocket.py#L37-L52) · [sample_from_pocket.py#L170-L176](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/sample_from_pocket.py#L170-L176)

**Model weights** · File listed

The author folder lists anchor-model.ckpt and pocket-gvp.ckpt. The wrapper defaults use different filenames. The README examples give explicit paths.

[trained_models folder](https://drive.google.com/drive/folders/1DQwIfibHIoFPGJP6aHBGiYRp87bCZFA0) · [README.md#L107-L130](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/README.md#L107-L130) · [sample_from_pocket.py#L38-L47](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/sample_from_pocket.py#L38-L47) · [extend_scaffold_crossdock.py#L37-L45](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/extend_scaffold_crossdock.py#L37-L45)

**Dataset split** · Code inspected

The processor reads split_by_name.pt. The active validation branch takes the first 500 training pairs despite an older comment mentioning 300. Custom PDBs have no membership check.

[data/CROSSDOCK/process_crossdock.py#L93-L107](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/data/CROSSDOCK/process_crossdock.py#L93-L107)

**Evaluation protocol** · Code inspected

The benchmark analyzer runs calculate_qvina2_score in the qvina branch. In the inspected loop other modes assign empty results despite a broader list of parser choices.

[analyze_generated_pocket_mols.py#L63-L66](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/analyze_generated_pocket_mols.py#L63-L66) · [analyze_generated_pocket_mols.py#L161-L183](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/analyze_generated_pocket_mols.py#L161-L183)


## autofragdiff-scaffold

**[AutoFragDiff · Scaffold extension from the test ligand](https://qianrong0709.github.io/PocketLens/#/methods/autofragdiff?config=autofragdiff-scaffold)** · [Original paper](https://arxiv.org/abs/2401.05370) · Checked 2026-12-24

**Inference entry** · Code inspected

extend_scaffold_crossdock.py obtains a Murcko scaffold from the reference test SDF, skips empty scaffolds and defines a 7 Å pocket from that ligand.

[extend_scaffold_crossdock.py#L82-L102](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/extend_scaffold_crossdock.py#L82-L102) · [extend_scaffold_crossdock.py#L119-L126](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/extend_scaffold_crossdock.py#L119-L126)

**Model weights** · File listed

The author folder lists anchor-model.ckpt and pocket-gvp.ckpt. The wrapper defaults use different filenames. The README examples give explicit paths.

[trained_models folder](https://drive.google.com/drive/folders/1DQwIfibHIoFPGJP6aHBGiYRp87bCZFA0) · [README.md#L107-L130](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/README.md#L107-L130) · [sample_from_pocket.py#L38-L47](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/sample_from_pocket.py#L38-L47) · [extend_scaffold_crossdock.py#L37-L45](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/extend_scaffold_crossdock.py#L37-L45)

**Dataset split** · Code inspected

The extension loop indexes the first 100 test pairs in split_by_name.pt. Skipping empty scaffolds can change the evaluated denominator.

[extend_scaffold_crossdock.py#L82-L102](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/extend_scaffold_crossdock.py#L82-L102)

**Evaluation protocol** · Partial evidence

The CLI describes docking-based fragment acceptance. In this revision the rejection_sampling flag only triggers a message. The wrapper skips reconstruction failures before export. The separate QVina2 analyzer does not establish a final evaluation on this scaffold subset.

[extend_scaffold_crossdock.py#L46-L49](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/extend_scaffold_crossdock.py#L46-L49) · [extend_scaffold_crossdock.py#L69-L74](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/extend_scaffold_crossdock.py#L69-L74) · [extend_scaffold_crossdock.py#L208-L217](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/extend_scaffold_crossdock.py#L208-L217) · [extend_scaffold_crossdock.py#L43-L52](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/extend_scaffold_crossdock.py#L43-L52) · [analyze_generated_pocket_mols.py#L167-L182](https://github.com/keiserlab/autofragdiff/blob/84f0885cb12e6ac4abc7558870f8d304c78c8a38/analyze_generated_pocket_mols.py#L167-L182)


## bind-pocket

**[BInD · Predefined receptor file](https://qianrong0709.github.io/PocketLens/#/methods/bind?config=bind-pocket)** · [Original paper](https://doi.org/10.1002/advs.202502702) · Checked 2026-12-23

**Inference entry** · Code inspected

Supplying receptor_fn skips extraction. Despite the YAML comment, prepare_input_data still checks the ligand path and passes it into processing. This version needs a ligand file.

[generate_single_pocket.py#L425-L448](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/generate_single_pocket.py#L425-L448) · [generate_single_pocket.py#L503-L510](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/generate_single_pocket.py#L503-L510) · [configs/generate_single_pocket.yaml#L4-L11](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/configs/generate_single_pocket.yaml#L4-L11)

**Model weights** · File listed

The author checkpoint link lists public.tar.gz. The example configuration uses a local save/public directory with the best model selection.

[public.tar.gz](https://drive.google.com/file/d/17H9IBra3z9VRfSGBU4U9qNl0uO0KyU-2/view) · [README.md#L58-L65](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/README.md#L58-L65) · [configs/generate_test_pockets.yaml#L14-L18](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/configs/generate_test_pockets.yaml#L14-L18)

**Dataset split** · Code inspected

The preprocessor defaults to sequence.pt. The test YAML selects the sequence-split test-only directory and separate POVME tables. The pocket-based alternative is not the default.

[process_crossdocked.py#L628-L636](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/process_crossdocked.py#L628-L636) · [process_crossdocked.py#L657-L662](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/process_crossdocked.py#L657-L662) · [configs/generate_test_pockets.yaml#L14-L24](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/configs/generate_test_pockets.yaml#L14-L24)

**Evaluation protocol** · Code inspected

The Vina helper distinguishes score_only, minimize and dock. Its own default is dock with exhaustiveness 8 and one pose. Caller overrides can change these values.

[main/evaluate/dock.py#L163-L185](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/main/evaluate/dock.py#L163-L185)


## bind-ref

**[BInD · Reference-selected site](https://qianrong0709.github.io/PocketLens/#/methods/bind?config=bind-ref)** · [Original paper](https://doi.org/10.1002/advs.202502702) · Checked 2026-12-23

**Inference entry** · Code inspected

The single-pocket wrapper crops a receptor from protein_fn using ligand_fn when receptor_fn is absent. The default size prior is POVME.

[generate_single_pocket.py#L425-L434](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/generate_single_pocket.py#L425-L434) · [generate_single_pocket.py#L503-L521](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/generate_single_pocket.py#L503-L521) · [configs/generate_single_pocket.yaml#L4-L26](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/configs/generate_single_pocket.yaml#L4-L26)

**Model weights** · File listed

The author checkpoint link lists public.tar.gz. The example configuration uses a local save/public directory with the best model selection.

[public.tar.gz](https://drive.google.com/file/d/17H9IBra3z9VRfSGBU4U9qNl0uO0KyU-2/view) · [README.md#L58-L65](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/README.md#L58-L65) · [configs/generate_test_pockets.yaml#L14-L18](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/configs/generate_test_pockets.yaml#L14-L18)

**Dataset split** · Code inspected

The preprocessor defaults to sequence.pt. The test YAML selects the sequence-split test-only directory and separate POVME tables. The pocket-based alternative is not the default.

[process_crossdocked.py#L628-L636](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/process_crossdocked.py#L628-L636) · [process_crossdocked.py#L657-L662](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/process_crossdocked.py#L657-L662) · [configs/generate_test_pockets.yaml#L14-L24](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/configs/generate_test_pockets.yaml#L14-L24)

**Evaluation protocol** · Code inspected

The Vina helper distinguishes score_only, minimize and dock. Its own default is dock with exhaustiveness 8 and one pose. Caller overrides can change these values.

[main/evaluate/dock.py#L163-L185](https://github.com/lee-jwon/BInD/blob/5c99b69ed2b4322f11ac42528ff84d8dd0c58b02/main/evaluate/dock.py#L163-L185)


## binddm-context

**[BindDM · Binding subcomplex selection](https://qianrong0709.github.io/PocketLens/#/methods/binddm?config=binddm-context)** · [Original paper](https://ojs.aaai.org/index.php/AAAI/article/download/29162/30198) · Checked 2026-12-24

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

**[CByG · Property gradient integration](https://qianrong0709.github.io/PocketLens/#/methods/cbyg?config=cbyg-properties)** · [Original paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b6d0df730c5976ad918bbf4fb30afe7d-Abstract-Conference.html) · Checked 2026-12-24

**Inference entry** · Code inspected

The NeurIPS supplement includes train_bfn_for_sample.py and a trainer.test call. The script changes to an author-local directory. Its default PDGFRb/sample_default.yaml was not found in the package. Verify the active guidance branch.

[NeurIPS supplement (ZIP) → source_code.zip → CByG/train_bfn_for_sample.py, lines 40–61, 169–228 and 358](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip) · [NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/config.yaml, data and evaluation](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip)

**Model weights** · File listed

The supplement lists checkpoints/last.ckpt and last.ckpt (44,544,642 bytes each). Their equality and coverage of all guided variants are unverified.

[NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/last.ckpt and last.ckpt](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip) · [NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/config.yaml, line 83](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip)

**Dataset split** · Code inspected

The saved pl_tr configuration selects CrossDocked pocket10 with crossdocked_pocket10_pose_split.pt. The alternative loader branch assigns the full dataset to train and test. Confirm the active branch and exact IDs.

[NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/config.yaml, lines 28–44](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip) · [NeurIPS supplement (ZIP) → source_code.zip → CByG/train_bfn_for_sample.py, lines 40–65](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip)

**Evaluation protocol** · Code inspected

The supplementary evaluator computes direct scoring and minimization in both vina_score and vina_dock, adding redocking only for vina_dock. Its QVina branch raises NotImplementedError. The saved configuration specifies 10 samples and vina_score. The paper uses 100 proposals per protein across 100 proteins and includes SMINA and GNINA. Those columns remain paper-level evidence.

[NeurIPS supplement (ZIP) → source_code.zip → CByG/checkpoints/config.yaml, lines 83–91](https://proceedings.neurips.cc/paper_files/paper/2025/file/b6d0df730c5976ad918bbf4fb30afe7d-Supplemental-Conference.zip) · [Section 6, Table 1](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b6d0df730c5976ad918bbf4fb30afe7d-Abstract-Conference.html)


## conditar-properties

**[conDitar-dev · Developability-aware generation](https://qianrong0709.github.io/PocketLens/#/methods/conditar?config=conditar-properties)** · [Original paper](https://arxiv.org/abs/2607.12349) · Checked 2026-12-21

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

**[D3FG · Functional-group construction](https://qianrong0709.github.io/PocketLens/#/methods/d3fg?config=d3fg-groups)** · [Original paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/6cdd4ce9330025967dd1ed0bed3010f5-Abstract.html) · Checked 2026-12-24

**Inference entry** · Code inspected

The original archive contains generate.py and configs/generate/fg_linker_stage.yml. The authors also point to CBGBench, which separates functional-group and linker configurations. Keep the two implementations distinct.

[d3fg.zip → d3fg/generate.py, lines 15–44 and configs/generate/fg_linker_stage.yml](https://github.com/EDAPINENUT/D3FG/blob/4a14484cd3e6bb0f214b52dc11de472b3bbafa67/d3fg.zip) · [README.md#L6-L9](https://github.com/EDAPINENUT/D3FG/blob/4a14484cd3e6bb0f214b52dc11de472b3bbafa67/README.md#L6-L9) · [sample.py#L54-L57](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/sample.py#L54-L57)

**Model weights** · Partial evidence

The authors released the sequential strategy. The later CBGBench listing contains two distinct pretrained.pt files, one each for functional groups and linkers. These files belong to the benchmark. The original archive still lacks a verified matching model and size predictors.

[CBGBench README.MD#L241-L262](https://github.com/EDAPINENUT/CBGBench/blob/983fca2a066e1ba9c9f06b2a61ef207ff3c86264/README.MD#L241-L262) · [CBGBench · denovo/d3fg_fg/pretrained.pt](https://drive.google.com/drive/folders/1v9hd3ePyxT2Aafe0W3gnb8kY9mJ8Jag0) · [CBGBench · denovo/d3fg_linker/pretrained.pt](https://drive.google.com/drive/folders/1McIrjPCD15A5Ayhl2w1gosgnQpqheWGM) · [D3FG issue 1 · release scope](https://github.com/EDAPINENUT/D3FG/issues/1#issuecomment-2350891259) · [CBGBench issue 13 · FG upload](https://github.com/EDAPINENUT/CBGBench/issues/13#issuecomment-2682430029) · [README.MD#L144-L165](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/README.MD#L144-L165) · [configs/denovo/test/d3fg_fg.yml#L1-L4](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/d3fg_fg.yml#L1-L4) · [configs/denovo/test/d3fg_linker.yml#L1-L4](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/d3fg_linker.yml#L1-L4) · [d3fg.zip → d3fg/generate.py, runner and size models](https://github.com/EDAPINENUT/D3FG/blob/4a14484cd3e6bb0f214b52dc11de472b3bbafa67/d3fg.zip)

**Dataset split** · Code inspected

The original two-stage file uses crossdocked_pocket10 and split_by_name.pt. CBGBench instead names split_by_name_10m.pt. The paper reports 100,000 pairs and 100 evaluation complexes.

[d3fg.zip → d3fg/configs/generate/fg_linker_stage.yml, dataset](https://github.com/EDAPINENUT/D3FG/blob/4a14484cd3e6bb0f214b52dc11de472b3bbafa67/d3fg.zip) · [configs/denovo/test/d3fg_fg.yml#L6-L10](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/d3fg_fg.yml#L6-L10) · [p. 7, experimental setup](https://arxiv.org/pdf/2306.13769)

**Evaluation protocol** · Code inspected

The archive exposes separate Vina and Gnina branches. Its default list includes vina_full while the redocking branch checks vina_dock. Default redocking cannot be inferred. The paper reports 100 valid molecules per pocket with Open Babel reconstruction and UFF refinement. CBGBench requests 200 samples.

[d3fg.zip → d3fg/evaluate.py, lines 35–55 and 78–85](https://github.com/EDAPINENUT/D3FG/blob/4a14484cd3e6bb0f214b52dc11de472b3bbafa67/d3fg.zip) · [pp. 7–8, setup and affinity evaluation](https://arxiv.org/pdf/2306.13769) · [configs/denovo/test/d3fg_fg.yml#L38-L41](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/d3fg_fg.yml#L38-L41)


## decode-position

**[DeCoDe · Position and conformation factors](https://qianrong0709.github.io/PocketLens/#/methods/decode?config=decode-position)** · [Original paper](https://proceedings.mlr.press/v306/yang26z.html) · Checked 2026-12-24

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


## decompdiff-beta

**[DecompDiff · External beta priors](https://qianrong0709.github.io/PocketLens/#/methods/decompdiff?config=decompdiff-beta)** · [Original paper](https://proceedings.mlr.press/v202/guan23a.html) · Checked 2026-12-23

**Inference entry** · Code inspected

The beta_prior branch loads an index-specific pickle and replaces the reference prior. The additional prior directory must match the selected records.

[scripts/sample_diffusion_decomp.py#L568-L578](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/scripts/sample_diffusion_decomp.py#L568-L578) · [scripts/sample_diffusion_decomp.py#L203-L224](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/scripts/sample_diffusion_decomp.py#L203-L224) · [README.md#L40-L45](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/README.md#L40-L45)

**Model weights** · File listed

The pretrained_models folder lists uni_o2_bond.pt, matching sampling_drift.yml. Auxiliary prior files are separate from these weights.

[pretrained_models folder](https://drive.google.com/drive/folders/1JAB5pp25rEM5Wt-i373_rrAyTsLvAACZ) · [configs/sampling_drift.yml#L14-L18](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/configs/sampling_drift.yml#L14-L18) · [README.md#L40-L45](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/README.md#L40-L45)

**Dataset split** · Code inspected

Both preprocessing and sampling select split_by_name.pt. The beta prior is addressed by example index, so the matching order matters.

[configs/preprocessing/crossdocked.yml#L1-L7](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/configs/preprocessing/crossdocked.yml#L1-L7) · [configs/sampling_drift.yml#L1-L9](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/configs/sampling_drift.yml#L1-L9) · [scripts/sample_diffusion_decomp.py#L569-L574](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/scripts/sample_diffusion_decomp.py#L569-L574)

**Evaluation protocol** · Code inspected

vina_full is the evaluator default and includes direct scoring, minimization and redocking. The vina branch runs docking alone and vina_score omits the search.

[scripts/evaluate_mol_from_meta_full.py#L79-L98](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/scripts/evaluate_mol_from_meta_full.py#L79-L98) · [scripts/evaluate_mol_from_meta_full.py#L132-L140](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/scripts/evaluate_mol_from_meta_full.py#L132-L140)


## decompdiff-ref

**[DecompDiff · Reference decomposition](https://qianrong0709.github.io/PocketLens/#/methods/decompdiff?config=decompdiff-ref)** · [Original paper](https://proceedings.mlr.press/v202/guan23a.html) · Checked 2026-12-23

**Inference entry** · Code inspected

The YAML selects ref_prior. The sampler uses reference arm and scaffold statistics, including size information, for its decomposition.

[scripts/sample_diffusion_decomp.py#L149-L178](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/scripts/sample_diffusion_decomp.py#L149-L178) · [configs/sampling_drift.yml#L19-L29](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/configs/sampling_drift.yml#L19-L29)

**Model weights** · File listed

The pretrained_models folder lists uni_o2_bond.pt, matching sampling_drift.yml. Auxiliary prior files are separate from these weights.

[pretrained_models folder](https://drive.google.com/drive/folders/1JAB5pp25rEM5Wt-i373_rrAyTsLvAACZ) · [configs/sampling_drift.yml#L14-L18](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/configs/sampling_drift.yml#L14-L18) · [README.md#L40-L45](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/README.md#L40-L45)

**Dataset split** · Code inspected

Both preprocessing and sampling select split_by_name.pt. The beta prior is addressed by example index, so the matching order matters.

[configs/preprocessing/crossdocked.yml#L1-L7](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/configs/preprocessing/crossdocked.yml#L1-L7) · [configs/sampling_drift.yml#L1-L9](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/configs/sampling_drift.yml#L1-L9) · [scripts/sample_diffusion_decomp.py#L569-L574](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/scripts/sample_diffusion_decomp.py#L569-L574)

**Evaluation protocol** · Code inspected

vina_full is the evaluator default and includes direct scoring, minimization and redocking. The vina branch runs docking alone and vina_score omits the search.

[scripts/evaluate_mol_from_meta_full.py#L79-L98](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/scripts/evaluate_mol_from_meta_full.py#L79-L98) · [scripts/evaluate_mol_from_meta_full.py#L132-L140](https://github.com/bytedance/DecompDiff/blob/ed4e7d8202c077cc4bd1b9ca626e173c24007f2a/scripts/evaluate_mol_from_meta_full.py#L132-L140)


## decompopt-local

**[DecompOpt · Local molecular optimization](https://qianrong0709.github.io/PocketLens/#/methods/decompopt?config=decompopt-local)** · [Original paper](https://openreview.net/forum?id=Y3BbxvAQS9) · Checked 2026-12-21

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


## deepicl-heuristic

**[DeepICL · Heuristic interactions without a reference ligand](https://qianrong0709.github.io/PocketLens/#/methods/deepicl?config=deepicl-heuristic)** · [Original paper](https://doi.org/10.1038/s41467-024-47011-2) · Checked 2026-12-23

**Inference entry** · Code inspected

The no-reference notebook processes the protein PDB and a supplied initial point with processor_no_ligand, writes test keys and invokes generate.py. The heuristic interaction condition depends on the chosen site.

[No-reference notebook · cells 4–9](https://drive.google.com/file/d/1Sg2mIeFut66KjAhZBgM-1nPqSmc9g7lC/view) · [README.md#L87-L91](https://github.com/ACE-KAIST/DeepICL/blob/69929d3dffe7d6ffc6a0d848fa5e51e004990207/README.md#L87-L91) · [script/generate.py#L38-L46](https://github.com/ACE-KAIST/DeepICL/blob/69929d3dffe7d6ffc6a0d848fa5e51e004990207/script/generate.py#L38-L46)

**Model weights** · File listed

The notebook selects best_model/save_best.pt, listed under script/ in the repository.

[script/best_model/save_best.pt](https://github.com/ACE-KAIST/DeepICL/blob/69929d3dffe7d6ffc6a0d848fa5e51e004990207/script/best_model/save_best.pt) · [No-reference notebook · cells 4–9](https://drive.google.com/file/d/1Sg2mIeFut66KjAhZBgM-1nPqSmc9g7lC/view)

**Dataset split** · Code inspected

generate.py reads test_keys.pkl. The two key directories are distinct. The authors warn that PDBbind 2020 training may overlap with the CrossDocked2020 benchmark. The notebook writes its own example key.

[script/generate.py#L38-L46](https://github.com/ACE-KAIST/DeepICL/blob/69929d3dffe7d6ffc6a0d848fa5e51e004990207/script/generate.py#L38-L46) · [crossdocked/keys/test_keys.pkl](https://github.com/ACE-KAIST/DeepICL/blob/69929d3dffe7d6ffc6a0d848fa5e51e004990207/crossdocked/keys/test_keys.pkl) · [data/keys/test_keys.pkl](https://github.com/ACE-KAIST/DeepICL/blob/69929d3dffe7d6ffc6a0d848fa5e51e004990207/data/keys/test_keys.pkl) · [README.md#L93-L95](https://github.com/ACE-KAIST/DeepICL/blob/69929d3dffe7d6ffc6a0d848fa5e51e004990207/README.md#L93-L95)

**Evaluation protocol** · Code inspected

evaluate.py computes validity, uniqueness among valid molecules and novelty among unique molecules. The notebook calls it with filter level 0. No docking mode follows from these metrics.

[script/evaluate.py#L62-L110](https://github.com/ACE-KAIST/DeepICL/blob/69929d3dffe7d6ffc6a0d848fa5e51e004990207/script/evaluate.py#L62-L110) · [No-reference notebook · cells 4–9](https://drive.google.com/file/d/1Sg2mIeFut66KjAhZBgM-1nPqSmc9g7lC/view)


## diffbp-joint

**[DiffBP · Joint ligand atom generation](https://qianrong0709.github.io/PocketLens/#/methods/diffbp?config=diffbp-joint)** · [Original paper](https://doi.org/10.1039/D4SC05894A) · Checked 2026-12-24

**Inference entry** · Code inspected

The paper repository delegates to CBGBench. Its sample.py names configs/denovo/test/diffbp.yml for de novo sampling. The loader appends a tag and checkpoint suffix to a path already ending in .pt. Reconcile this before use.

[configs/denovo/test/diffbp.yml#L1-L19](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/diffbp.yml#L1-L19) · [sample.py#L54-L57](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/sample.py#L54-L57) · [sample.py#L109-L123](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/sample.py#L109-L123) · [README.md#L6-L9](https://github.com/EDAPINENUT/DiffBP/blob/9f6482109917d03a44d22f44df6fe2215ef7fe6c/README.md#L6-L9)

**Model weights** · Partial evidence

The author-linked benchmark YAML names 4848000.pt. A later README illustrates pretrained.pt. The inspected de novo folder listed five subfolders and no DiffBP entry. This leaves the matching checkpoint unresolved.

[CBGBench README.MD#L241-L262](https://github.com/EDAPINENUT/CBGBench/blob/983fca2a066e1ba9c9f06b2a61ef207ff3c86264/README.MD#L241-L262) · [CBGBench configs/denovo/test/diffbp.yml#L1-L9](https://github.com/EDAPINENUT/CBGBench/blob/983fca2a066e1ba9c9f06b2a61ef207ff3c86264/configs/denovo/test/diffbp.yml#L1-L9) · [CBGBench · de novo folder listing](https://drive.google.com/drive/folders/1uWQVc07Zp9jDHP3CmLhPx9NSWi1qk08T) · [configs/denovo/test/diffbp.yml#L1-L4](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/diffbp.yml#L1-L4) · [README.MD#L144-L165](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/README.MD#L144-L165)

**Dataset split** · Code inspected

CBGBench uses the v1.1 pocket10 data with split_by_name_10m.pt. The original paper follows GraphBP and LiGAN. Equivalence of these partitions is unresolved.

[configs/denovo/test/diffbp.yml#L6-L12](https://github.com/EDAPINENUT/CBGBench/blob/809cfdf75787a5ef13253241a375e40aeef2bc30/configs/denovo/test/diffbp.yml#L6-L12) · [Section 5.1, datasets](https://arxiv.org/pdf/2211.11214)

**Evaluation protocol** · Code inspected

The author-linked benchmark runs all three modes and reports means and medians before a separate negative-docking-score filter. The paper instead reports Gnina CNN affinity and the share of better-than-reference proposals. Do not compare these columns directly.

[CBGBench evaluate_scripts/evaluate_chem_single.py#L44-L63](https://github.com/EDAPINENUT/CBGBench/blob/983fca2a066e1ba9c9f06b2a61ef207ff3c86264/evaluate_scripts/evaluate_chem_single.py#L44-L63) · [CBGBench evaluate_scripts/evaluate_chem_single.py#L123-L135](https://github.com/EDAPINENUT/CBGBench/blob/983fca2a066e1ba9c9f06b2a61ef207ff3c86264/evaluate_scripts/evaluate_chem_single.py#L123-L135) · [CBGBench evaluate_scripts/evaluate.sh#L19-L28](https://github.com/EDAPINENUT/CBGBench/blob/983fca2a066e1ba9c9f06b2a61ef207ff3c86264/evaluate_scripts/evaluate.sh#L19-L28) · [CBGBench README.MD#L206-L213](https://github.com/EDAPINENUT/CBGBench/blob/983fca2a066e1ba9c9f06b2a61ef207ff3c86264/README.MD#L206-L213) · [Section 5.1, metrics](https://arxiv.org/pdf/2211.11214)


## diffdecip-scaffold

**[DiffDecip · Scaffold decoration](https://qianrong0709.github.io/PocketLens/#/methods/diffdecip?config=diffdecip-scaffold)** · [Original paper](https://arxiv.org/abs/2505.05874) · Checked 2026-12-24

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

**[DiffFBDD · Pocket-conditioned fragment generation](https://qianrong0709.github.io/PocketLens/#/methods/difffbdd?config=difffbdd-fragments)** · [Original paper](https://doi.org/10.1109/JBHI.2024.3491318) · Checked 2026-12-24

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


## diffgui-pocket

**[DiffGui · Prepared pocket mode](https://qianrong0709.github.io/PocketLens/#/methods/diffgui?config=diffgui-pocket)** · [Original paper](https://doi.org/10.1038/s41467-025-63245-0) · Checked 2026-12-23

**Inference entry** · Code inspected

The sample YAML selects pocket mode, a target PDB and de novo generation. The wrapper has a separate indexed test branch.

[scripts/sample.py#L168-L190](https://github.com/QiaoyuHu89/DiffGui/blob/f2f90b560ad32db9d584a3b7b153420dc1e8d258/scripts/sample.py#L168-L190) · [configs/sample/sample.yml#L1-L24](https://github.com/QiaoyuHu89/DiffGui/blob/f2f90b560ad32db9d584a3b7b153420dc1e8d258/configs/sample/sample.yml#L1-L24)

**Model weights** · File listed

The linked folder lists trained.pt and bond_trained.pt. The YAML names both the generator and bond predictor.

[Model and dataset folder](https://drive.google.com/drive/folders/1pQk1FASCnCLjYRd7yc17WfctoHR50s2r) · [configs/sample/sample.yml#L1-L14](https://github.com/QiaoyuHu89/DiffGui/blob/f2f90b560ad32db9d584a3b7b153420dc1e8d258/configs/sample/sample.yml#L1-L14)

**Dataset split** · Code inspected

The active YAML selects PDBbind v2020 and PDBbind_pocket10_split.pt. The README specifies 17,327 training, 1,825 validation and 100 test examples. CrossDocked uses a different partition.

[configs/sample/sample.yml#L30-L39](https://github.com/QiaoyuHu89/DiffGui/blob/f2f90b560ad32db9d584a3b7b153420dc1e8d258/configs/sample/sample.yml#L30-L39) · [README.md#L60-L81](https://github.com/QiaoyuHu89/DiffGui/blob/f2f90b560ad32db9d584a3b7b153420dc1e8d258/README.md#L60-L81) · [data/split_dataset.py#L27-L37](https://github.com/QiaoyuHu89/DiffGui/blob/f2f90b560ad32db9d584a3b7b153420dc1e8d258/data/split_dataset.py#L27-L37)

**Evaluation protocol** · Code inspected

The pocket sampling branch computes score_only at exhaustiveness 16. The batch evaluator also runs minimization for vina_score and adds redocking for vina_dock.

[scripts/sample.py#L316-L326](https://github.com/QiaoyuHu89/DiffGui/blob/f2f90b560ad32db9d584a3b7b153420dc1e8d258/scripts/sample.py#L316-L326) · [scripts/evaluate.py#L124-L149](https://github.com/QiaoyuHu89/DiffGui/blob/f2f90b560ad32db9d584a3b7b153420dc1e8d258/scripts/evaluate.py#L124-L149)


## diffint-hbond

**[DiffInt · Specified hydrogen bonds](https://qianrong0709.github.io/PocketLens/#/methods/diffint?config=diffint-hbond)** · [Original paper](https://doi.org/10.1021/acs.jcim.4c01385) · Checked 2026-12-24

**Inference entry** · Code inspected

test_npz.py reads the processed test.npz and a checkpoint. hbond_double.py prepares interaction features before sampling. The single-complex script is a separate route.

[test_npz.py#L53-L105](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/test_npz.py#L53-L105) · [README.md#L69-L94](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/README.md#L69-L94)

**Model weights** · File listed

best_model.ckpt is present in the official tree (77,508,580 bytes).

[checkpoints/best_model.ckpt](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/checkpoints/best_model.ckpt) · [README.md#L90-L94](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/README.md#L90-L94)

**Dataset split** · Code inspected

CrossDocked split_by_name.pt. Preprocessing samples 300 training entries for validation without removing them from training. Treat validation as overlapping.

[process_crossdock.py#L274-L286](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/process_crossdock.py#L274-L286)

**Evaluation protocol** · Code inspected

The test loop reports validity using non-null processed molecules divided by all attempted batch slots, before truncating the saved outputs. The paper evaluates hydrogen-bond reconstruction on 93 pockets with reference bonds. The raw-pose ratio may exceed one. The interaction metric and docking setup remain unverified in this route.

[test_npz.py#L136-L172](https://github.com/sekijima-lab/DiffInt/blob/da22371699320eb60b3ce53fe2a73b6cabbe31d3/test_npz.py#L136-L172) · [Results, Table 1 and hydrogen-bond reconstruction](https://doi.org/10.1021/acs.jcim.4c01385) · [Table 4, DiffInt and footnote b](https://doi.org/10.1039/D6DD00558F)


## difflinker-full

**[DiffLinker · Linker between supplied fragments](https://qianrong0709.github.io/PocketLens/#/methods/difflinker?config=difflinker-full)** · [Original paper](https://doi.org/10.1038/s42256-024-00815-9) · Checked 2026-12-23

**Inference entry** · Code inspected

generate_with_protein.py derives a pocket from positioned fragments. Linker size is explicit. Anchor requirements depend on the model family.

[generate_with_protein.py#L39-L62](https://github.com/igashov/DiffLinker/blob/fafbe47afe6cf068e9e1b23e7145377fb0f89f89/generate_with_protein.py#L39-L62) · [generate_with_protein.py#L85-L108](https://github.com/igashov/DiffLinker/blob/fafbe47afe6cf068e9e1b23e7145377fb0f89f89/generate_with_protein.py#L85-L108) · [README.md#L107-L113](https://github.com/igashov/DiffLinker/blob/fafbe47afe6cf068e9e1b23e7145377fb0f89f89/README.md#L107-L113)

**Model weights** · File listed

Zenodo lists pockets_difflinker_full_no_anchors_fc_pdb_excluded.ckpt. The full-protein example renames it locally. Distinguish the backbone and anchor-conditioned alternatives.

[Zenodo 10988017 · pocket checkpoints](https://zenodo.org/records/10988017) · [README.md#L107-L119](https://github.com/igashov/DiffLinker/blob/fafbe47afe6cf068e9e1b23e7145377fb0f89f89/README.md#L107-L119)

**Dataset split** · Code inspected

The pocket splitter assigns by PDB ID using the MOAD test and validation lists. Remaining IDs enter training.

[data/pocket/filter_and_train_test_split.py#L10-L22](https://github.com/igashov/DiffLinker/blob/fafbe47afe6cf068e9e1b23e7145377fb0f89f89/data/pocket/filter_and_train_test_split.py#L10-L22) · [resources/moad_test_pdbs.txt](https://github.com/igashov/DiffLinker/blob/fafbe47afe6cf068e9e1b23e7145377fb0f89f89/resources/moad_test_pdbs.txt) · [resources/moad_val_pdbs.txt](https://github.com/igashov/DiffLinker/blob/fafbe47afe6cf068e9e1b23e7145377fb0f89f89/resources/moad_val_pdbs.txt)

**Evaluation protocol** · Code inspected

The supplied metric script checks fragment-aware validity, uniqueness and novelty. These assess linker generation without establishing a receptor docking protocol.

[compute_metrics.py#L68-L92](https://github.com/igashov/DiffLinker/blob/fafbe47afe6cf068e9e1b23e7145377fb0f89f89/compute_metrics.py#L68-L92) · [compute_metrics.py#L147-L181](https://github.com/igashov/DiffLinker/blob/fafbe47afe6cf068e9e1b23e7145377fb0f89f89/compute_metrics.py#L147-L181)


## diffpharma-constraints

**[DiffPharma · Interaction constraints](https://qianrong0709.github.io/PocketLens/#/methods/diffpharma?config=diffpharma-constraints)** · [Original paper](https://doi.org/10.1038/s44386-026-00040-x) · Checked 2026-12-24

**Inference entry** · Code inspected

test_npz.py reads a processed test.npz with pocket features and separate hydrogen-bond and hydrophobic interaction tensors. The single-structure script is a different interface.

[test_npz.py#L54-L99](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/test_npz.py#L54-L99) · [test_npz.py#L121-L142](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/test_npz.py#L121-L142) · [README.md#L69-L95](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/README.md#L69-L95)

**Model weights** · File listed

Zenodo lists DiffPharma_best.ckpt, dataset.zip and generated_molecules.zip as distinct files. Only the first is a checkpoint.

[Files, DiffPharma_best.ckpt](https://zenodo.org/records/15428723) · [README.md#L83-L95](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/README.md#L83-L95)

**Dataset split** · Code inspected

CrossDocked split_by_name.pt. Preprocessing samples 300 training entries for validation without removing them from training. Treat validation as overlapping. The paper reports 100,000 training and 100 test pairs before preprocessing losses.

[process_crossdock.py#L274-L286](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/process_crossdock.py#L274-L286) · [Methods, clustering and data split](https://doi.org/10.1038/s44386-026-00040-x)

**Evaluation protocol** · Code inspected

The test loop reports validity using non-null processed molecules divided by all attempted batch slots, before truncating the saved outputs. The paper uses residue-wise cosine similarity. Its Vina-GPU+ example concerns redocking. The interaction metric and docking setup remain unverified in this route.

[test_npz.py#L173-L209](https://github.com/sekijima-lab/DiffPharma/blob/3ef781142cab3accaddab03b8ec4be860e878eed/test_npz.py#L173-L209) · [Results, interaction reproducibility and Fig. 5](https://doi.org/10.1038/s44386-026-00040-x) · [Supplementary Tables 1–3](https://static-content.springer.com/esm/art%3A10.1038%2Fs44386-026-00040-x/MediaObjects/44386_2026_40_MOESM1_ESM.pdf)


## diffsbdd-ref

**[DiffSBDD · Conditional full atom / reference-defined pocket](https://qianrong0709.github.io/PocketLens/#/methods/diffsbdd?config=diffsbdd-ref)** · [Original paper](https://doi.org/10.1038/s43588-024-00737-x) · Checked 2026-12-23

**Inference entry** · Code inspected

generate_ligands.py passes ref_ligand to define the site from a ligand. The ligand node count is an independent option.

[generate_ligands.py#L13-L23](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/generate_ligands.py#L13-L23) · [generate_ligands.py#L45-L56](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/generate_ligands.py#L45-L56)

**Model weights** · File listed

Zenodo distinguishes conditional and joint weights, full-atom and Cα representations, and two datasets. crossdocked_fullatom_cond.ckpt is the conditional full-atom example here.

[Zenodo 8183747 · checkpoint matrix](https://zenodo.org/records/8183747) · [README.md#L78-L87](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/README.md#L78-L87) · [configs/crossdock_fullatom_cond.yml#L6-L12](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/configs/crossdock_fullatom_cond.yml#L6-L12)

**Dataset split** · Code inspected

The CrossDocked processor copies 300 training examples for validation. The separate test preparation script reads the test IDs from split_by_name.pt. The MOAD release has a different partition.

[process_crossdock.py#L280-L291](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/process_crossdock.py#L280-L291) · [data/prepare_crossdocked.py#L10-L19](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/data/prepare_crossdocked.py#L10-L19)

**Evaluation protocol** · Code inspected

The released qvina2.1 helper searches a 20 Å box with default exhaustiveness 16. Generation can independently apply a relaxation step.

[analysis/docking.py#L59-L61](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/analysis/docking.py#L59-L61) · [analysis/docking.py#L94-L103](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/analysis/docking.py#L94-L103) · [generate_ligands.py#L50-L56](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/generate_ligands.py#L50-L56)


## diffsbdd-residues

**[DiffSBDD · Conditional full atom / residue-defined pocket](https://qianrong0709.github.io/PocketLens/#/methods/diffsbdd?config=diffsbdd-residues)** · [Original paper](https://doi.org/10.1038/s43588-024-00737-x) · Checked 2026-12-23

**Inference entry** · Code inspected

generate_ligands.py passes resi_list to define a site by residue identifiers. The ligand node count is an independent option.

[generate_ligands.py#L13-L23](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/generate_ligands.py#L13-L23) · [generate_ligands.py#L45-L56](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/generate_ligands.py#L45-L56)

**Model weights** · File listed

Zenodo distinguishes conditional and joint weights, full-atom and Cα representations, and two datasets. crossdocked_fullatom_cond.ckpt is the conditional full-atom example here.

[Zenodo 8183747 · checkpoint matrix](https://zenodo.org/records/8183747) · [README.md#L78-L87](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/README.md#L78-L87) · [configs/crossdock_fullatom_cond.yml#L6-L12](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/configs/crossdock_fullatom_cond.yml#L6-L12)

**Dataset split** · Code inspected

The CrossDocked processor copies 300 training examples for validation. The separate test preparation script reads the test IDs from split_by_name.pt. The MOAD release has a different partition.

[process_crossdock.py#L280-L291](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/process_crossdock.py#L280-L291) · [data/prepare_crossdocked.py#L10-L19](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/data/prepare_crossdocked.py#L10-L19)

**Evaluation protocol** · Code inspected

The released qvina2.1 helper searches a 20 Å box with default exhaustiveness 16. Generation can independently apply a relaxation step.

[analysis/docking.py#L59-L61](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/analysis/docking.py#L59-L61) · [analysis/docking.py#L94-L103](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/analysis/docking.py#L94-L103) · [generate_ligands.py#L50-L56](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/generate_ligands.py#L50-L56)


## druggps-motif

**[DrugGPS · Motif-based / subpocket prototypes](https://qianrong0709.github.io/PocketLens/#/methods/druggps?config=druggps-motif)** · [Original paper](https://proceedings.mlr.press/v202/zhang23z.html) · Checked 2026-12-23

**Inference entry** · Code inspected

sample.py loads a vocabulary, masks the ligand in a test example and passes its stored pocket_center to the generator. Record how the center was obtained.

[sample.py#L319-L336](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/sample.py#L319-L336) · [sample.py#L291-L307](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/sample.py#L291-L307) · [sample.py#L360-L365](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/sample.py#L360-L365)

**Model weights** · File listed

The sampling YAML names checkpoints/checkpoint.pt. The root-level druggps.pt is a different file.

[checkpoints/checkpoint.pt](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/checkpoints/checkpoint.pt) · [configs/sample.yml#L1-L8](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/configs/sample.yml#L1-L8)

**Dataset split** · Code inspected

The sample and training YAML files select seq_split.pt. pocket_split.pt is another available partition.

[configs/sample.yml#L1-L8](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/configs/sample.yml#L1-L8) · [configs/train_model.yml#L47-L51](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/configs/train_model.yml#L47-L51) · [data/seq_split.pt](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/data/seq_split.pt) · [data/pocket_split.pt](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/data/pocket_split.pt)

**Evaluation protocol** · Code inspected

The separate sample_new.py helper scores, minimizes and redocks with exhaustiveness 64 and 32 poses, returning the first docking energy. This helper is distinct from sample.py.

[sample_new.py#L153-L166](https://github.com/zaixizhang/DrugGPS_ICML23/blob/94ad31eede7f4d3afe0082503c9b82803ce24bd5/sample_new.py#L153-L166)


## dynamicflow-apo-like

**[DynamicFlow · Predicted apo-like starting pocket](https://qianrong0709.github.io/PocketLens/#/methods/dynamicflow?config=dynamicflow-apo-like)** · [Original paper](https://openreview.net/forum?id=9qS3HzSDNv) · Checked 2026-12-24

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

**[ED2Mol · Predicted density and fragment extension](https://qianrong0709.github.io/PocketLens/#/methods/ed2mol?config=ed2mol-density)** · [Original paper](https://doi.org/10.1038/s42256-025-01095-7) · Checked 2026-12-24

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

In the de novo comparison the authors request 1,000 outputs per baseline, minimize with SMINA and retain successful generations. Binding efficiency divides minimized affinity by heavy-atom count. PoseBusters pass and failure rates have different directions. The generation code uses density fit and interaction scores internally. Those calculations cannot establish the reported SMINA procedure.

[Generate.py#L122-L132](https://github.com/pineappleK/ED2Mol/blob/3205639a1bf0d8d126f67e7f2a88e48387f5e32a/Generate.py#L122-L132) · [Generate.py#L151-L159](https://github.com/pineappleK/ED2Mol/blob/3205639a1bf0d8d126f67e7f2a88e48387f5e32a/Generate.py#L151-L159) · [Section S3, implementation of baselines and Supplementary Tables 1–3](https://static-content.springer.com/esm/art%3A10.1038%2Fs42256-025-01095-7/MediaObjects/42256_2025_1095_MOESM1_ESM.pdf) · [Table 4, separate hit-optimization example](https://doi.org/10.1039/D6DD00558F)


## edmolgpt-calculated

**[EDMolGPT · Holo-filler density with reference cues](https://qianrong0709.github.io/PocketLens/#/methods/edmolgpt?config=edmolgpt-calculated)** · [Original paper](https://proceedings.mlr.press/v306/chen26ai.html) · Checked 2026-12-24

**Inference entry** · Code inspected

main.py reads typed density points from an input directory and loads the selected model. Explicit input and model paths are needed because the parser defaults are empty. The template without paths is incomplete.

[main.py#L77-L95](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/main.py#L77-L95) · [main.py#L185-L199](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/main.py#L185-L199) · [README.md#L64-L75](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/README.md#L64-L75)

**Model weights** · File listed

The authors’ folder lists caled_ckpt.pt and exped_ckpt.pt. This record covers the calculated-density branch only.

[edmolgpt_ckpt, two files](https://drive.google.com/drive/folders/1ws1crHd4CmQqdRvipnG-zVC5wnHc_IkP) · [README.md#L64-L75](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/README.md#L64-L75)

**Dataset split** · Paper reports

Approximately two million filtered molecules supply calculated-density pretraining. DUD-E has 101 receptors for CalED. The 92 matched experimental structures belong to ExpED. The CLI passes an input directory to the evaluation loader. It does not identify which inputs constitute the 101-receptor CalED comparison.

[main.py#L77-L86](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/main.py#L77-L86) · [main.py#L185-L195](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/main.py#L185-L195) · [Section 4.1 and Appendix F.1](https://proceedings.mlr.press/v306/chen26ai.html)

**Evaluation protocol** · Paper reports

The paper generates 1,000 molecules per receptor. It evaluates ECFP4 recovery above 0.5 and Glide SP min-in-place versus redocking. The public parser defaults to 100, so sample budgets differ. The writer counts saved molecules and skips exceptions. That counter does not measure recovery or affinity.

[main.py#L172-L181](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/main.py#L172-L181) · [Section 4.1, recovery and binding affinity](https://proceedings.mlr.press/v306/chen26ai.html) · [main.py#L185-L190](https://github.com/JiahaoChen1/EDMolGPT/blob/c57061a21b8e97ef64cd8a19b346852ec7858595/main.py#L185-L190)


## epmolgen-electrostatics

**[EPMolGen · Pocket with topology](https://qianrong0709.github.io/PocketLens/#/methods/epmolgen?config=epmolgen-electrostatics)** · [Original paper](https://doi.org/10.1038/s41467-025-65542-0) · Checked 2026-12-24

**Inference entry** · Code inspected

sample_main.py passes a receptor pocket and topology dictionary to Protein. Explicit assignments after parsing replace the CLI pocket, topology and checkpoint paths.

[sample_main.py#L39-L65](https://github.com/atzhenyuyang/EPMolGen/blob/b512cd64cc2282edc3982d07e777ed8fc8bdfaf5/sample_main.py#L39-L65)

**Model weights** · File listed

The root lists model_ckpt.pt. The hard-coded path in the sample script is specific to the author environment.

[model_ckpt.pt](https://github.com/atzhenyuyang/EPMolGen/blob/b512cd64cc2282edc3982d07e777ed8fc8bdfaf5/model_ckpt.pt) · [sample_main.py#L42-L46](https://github.com/atzhenyuyang/EPMolGen/blob/b512cd64cc2282edc3982d07e777ed8fc8bdfaf5/sample_main.py#L42-L46)

**Dataset split** · Code inspected

The fine-tuning script requests 100 validation examples. The loader shuffles indices with seed 0 and assigns the first 100 to validation. The paper reports 157,960 filtered CrossDocked2020 complexes. Recovering exact IDs would also require the original LMDB ordering. The ten test cases are separate.

[finetuning.py#L33-L35](https://github.com/atzhenyuyang/EPMolGen/blob/b512cd64cc2282edc3982d07e777ed8fc8bdfaf5/finetuning.py#L33-L35) · [EPMolGen/tools/dataloader.py#L89-L97](https://github.com/atzhenyuyang/EPMolGen/blob/b512cd64cc2282edc3982d07e777ed8fc8bdfaf5/EPMolGen/tools/dataloader.py#L89-L97) · [Model training · Supplementary Table S11](https://doi.org/10.1038/s41467-025-65542-0) · [README.md#L125-L129](https://github.com/atzhenyuyang/EPMolGen/blob/b512cd64cc2282edc3982d07e777ed8fc8bdfaf5/README.md#L125-L129)

**Evaluation protocol** · Code inspected

The generator reports validity as saved SMILES count divided by molecule_number and uniqueness as distinct SMILES divided by saved count. The loop assigns mol only for truthy results and lacks a zero-count guard for uniqueness. Treat failed attempts carefully. ChemScore on the ten targets and the separate Glide case are paper-level evidence.

[EPMolGen/sample.py#L421-L459](https://github.com/atzhenyuyang/EPMolGen/blob/b512cd64cc2282edc3982d07e777ed8fc8bdfaf5/EPMolGen/sample.py#L421-L459) · [sample_main.py#L93-L96](https://github.com/atzhenyuyang/EPMolGen/blob/b512cd64cc2282edc3982d07e777ed8fc8bdfaf5/sample_main.py#L93-L96) · [Table 1 and Supplementary Table S8](https://doi.org/10.1038/s41467-025-65542-0)


## flag-motifs

**[FLAG · Sequential motif construction](https://qianrong0709.github.io/PocketLens/#/methods/flag?config=flag-motifs)** · [Original paper](https://openreview.net/forum?id=Rq13idF0F73) · Checked 2026-12-24

**Inference entry** · Code inspected

motif_sample.py reads an indexed test pair, the ligand-derived center, a motif vocabulary and the configured weights.

[motif_sample.py#L495-L517](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/motif_sample.py#L495-L517) · [motif_sample.py#L462-L475](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/motif_sample.py#L462-L475) · [configs/sample.yml#L1-L15](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/configs/sample.yml#L1-L15)

**Model weights** · File listed

The linked FLAG folder lists pretrained.pt. The separately linked flag_gen.pt contains generated structures.

[FLAG_checkpoint, pretrained.pt](https://drive.google.com/drive/folders/1NI-Tl7YzyMsfljEZXaTxbpuiO7lvUBt9) · [README.md#L42-L50](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/README.md#L42-L50)

**Dataset split** · Code inspected

The sampling configuration points to pdbbind_pocket10. The loader drops split names missing from name2id. The sampler selects an indexed item from the test subset. Training points to crossdocked_pocket10. The shared split filename does not establish identical membership.

[configs/sample.yml#L1-L4](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/configs/sample.yml#L1-L4) · [utils/datasets/__init__.py#L7-L19](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/utils/datasets/__init__.py#L7-L19) · [motif_sample.py#L502-L509](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/motif_sample.py#L502-L509) · [configs/train_model.yml#L52-L54](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/configs/train_model.yml#L52-L54) · [configs/sample.yml#L1-L7](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/configs/sample.yml#L1-L7) · [data/README.md#L1-L4](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/data/README.md#L1-L4) · [data/split_by_name.pt](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/data/split_by_name.pt)

**Evaluation protocol** · Code inspected

The sampling script scores, optimizes and then docks with Vina. It retrieves the top docked energy. This script path is distinct from the QVina wrapper in utils/docking.py.

[motif_sample.py#L135-L148](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/motif_sample.py#L135-L148) · [motif_sample.py#L578-L585](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/motif_sample.py#L578-L585) · [utils/docking.py#L123-L131](https://github.com/zaixizhang/FLAG/blob/be031f90e0cc822ffbca11c9bf47ceeb809987d5/utils/docking.py#L123-L131)


## flexsbdd-apo

**[FlexSBDD · Local protein adjustment](https://qianrong0709.github.io/PocketLens/#/methods/flexsbdd?config=flexsbdd-apo)** · [Original paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/60fb8cf8000f0386063fb24ead366330-Abstract-Conference.html) · Checked 2026-12-24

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


## flowr-pdb

**[FLOWR · Full protein file and ligand-defined crop](https://qianrong0709.github.io/PocketLens/#/methods/flowr?config=flowr-pdb)** · [Original paper](https://doi.org/10.1038/s43588-026-00998-8) · Checked 2026-12-23

**Inference entry** · Code inspected

generate_from_pdb.py passes the ligand file and the pocket cutoff to process_complex when cropping a protein. The example documents a 6 Å cutoff.

[flowr/gen/generate_from_pdb.py#L436-L453](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/flowr/gen/generate_from_pdb.py#L436-L453) · [scripts/gen_pdb.sl#L30-L36](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/scripts/gen_pdb.sl#L30-L36) · [README.md#L112-L124](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/README.md#L112-L124)

**Model weights** · File listed

Zenodo lists flowr_withHs.ckpt and flowr_noHs.ckpt. Choose a consistent hydrogen representation for structure preparation and evaluation.

[Zenodo 15737419 · model files](https://zenodo.org/records/15737419) · [README.md#L71-L76](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/README.md#L71-L76)

**Dataset split** · Code inspected

The SPINDR benchmark loader opens test.smol. The file wrapper processes user-supplied structures independently of the released train, validation and test files.

[flowr/gen/generate_multi.py#L61-L75](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/flowr/gen/generate_multi.py#L61-L75) · [README.md#L77-L89](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/README.md#L77-L89)

**Evaluation protocol** · Code inspected

The PoseBusters evaluator uses the generated ligands, reference ligand and receptor. The PDB wrapper also requires the reference ligand for interaction recovery. These are separate from reference-free generation.

[flowr/eval/evaluate_posebusters.py#L23-L58](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/flowr/eval/evaluate_posebusters.py#L23-L58) · [flowr/gen/generate_from_pdb.py#L791-L807](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/flowr/gen/generate_from_pdb.py#L791-L807)


## flowr-pocket

**[FLOWR · Prepared pocket file](https://qianrong0709.github.io/PocketLens/#/methods/flowr?config=flowr-pocket)** · [Original paper](https://doi.org/10.1038/s43588-026-00998-8) · Checked 2026-12-23

**Inference entry** · Code inspected

generate_from_pdb.py requires num_heavy_atoms for a localized pocket without a ligand. The loader adds a placeholder ligand.

[flowr/gen/generate_from_pdb.py#L436-L453](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/flowr/gen/generate_from_pdb.py#L436-L453) · [scripts/gen_pdb.sl#L30-L36](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/scripts/gen_pdb.sl#L30-L36) · [README.md#L112-L124](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/README.md#L112-L124)

**Model weights** · File listed

Zenodo lists flowr_withHs.ckpt and flowr_noHs.ckpt. Choose a consistent hydrogen representation for structure preparation and evaluation.

[Zenodo 15737419 · model files](https://zenodo.org/records/15737419) · [README.md#L71-L76](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/README.md#L71-L76)

**Dataset split** · Code inspected

The SPINDR benchmark loader opens test.smol. The file wrapper processes user-supplied structures independently of the released train, validation and test files.

[flowr/gen/generate_multi.py#L61-L75](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/flowr/gen/generate_multi.py#L61-L75) · [README.md#L77-L89](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/README.md#L77-L89)

**Evaluation protocol** · Code inspected

The PoseBusters evaluator uses the generated ligands, reference ligand and receptor. The PDB wrapper also requires the reference ligand for interaction recovery. These are separate from reference-free generation.

[flowr/eval/evaluate_posebusters.py#L23-L58](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/flowr/eval/evaluate_posebusters.py#L23-L58) · [flowr/gen/generate_from_pdb.py#L791-L807](https://github.com/jule-c/flowr/blob/bbb8bfb4e8d8dd16bff1d56a7f96246920e643ba/flowr/gen/generate_from_pdb.py#L791-L807)


## fraggen-dihedral

**[FragGen · Dihedral prediction variant](https://qianrong0709.github.io/PocketLens/#/methods/fraggen?config=fraggen-dihedral)** · [Original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11575641/) · Checked 2026-12-24

**Inference entry** · Code inspected

gen_from_pdb.py reads the surface mesh and fragment database. The dihedral route takes the prediction type from the checkpoint. The SDF filename also labels the output directory.

[gen_from_pdb.py#L68-L98](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/gen_from_pdb.py#L68-L98) · [configs/sample_dihedral.yml#L1-L12](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/configs/sample_dihedral.yml#L1-L12) · [README.md#L33-L53](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/README.md#L33-L53) · [gen_from_pdb.py#L26-L42](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/gen_from_pdb.py#L26-L42)

**Model weights** · File listed

The ZIP directory for surfgen_ckpt.zip contains dihedral_208.pt, matching this variant’s sampling YAML.

[Zenodo 11119040 · ZIP directory](https://zenodo.org/records/11119040) · [configs/sample_dihedral.yml#L9-L12](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/configs/sample_dihedral.yml#L9-L12) · [README.md#L53](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/README.md#L53)

**Dataset split** · Code inspected

The dihedral YAML names the CrossDocked test partition and split_by_name.pt. The surface example runs on supplied files outside the split loader.

[configs/sample_dihedral.yml#L1-L11](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/configs/sample_dihedral.yml#L1-L11) · [README.md#L50-L55](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/README.md#L50-L55)

**Evaluation protocol** · Paper reports

The paper compares Vina scores, QED and synthetic accessibility. The exact docking mode for this variant was not isolated from the table label. The shared sampler discards very small, duplicate and disconnected outputs before saving. These output filters alone cannot establish the variant-specific scoring protocol.

[gen_from_pdb.py#L149-L163](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/gen_from_pdb.py#L149-L163) · [Results · molecular properties and geometry variants](https://pmc.ncbi.nlm.nih.gov/articles/PMC11575641/)


## fraggen-geomgnn

**[FragGen · GeomGNN variant](https://qianrong0709.github.io/PocketLens/#/methods/fraggen?config=fraggen-geomgnn)** · [Original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11575641/) · Checked 2026-12-24

**Inference entry** · Code inspected

gen_from_pdb.py reads the surface mesh and fragment database. The cartesian (GeomGNN) route takes the prediction type from the checkpoint. The SDF filename also labels the output directory.

[gen_from_pdb.py#L68-L98](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/gen_from_pdb.py#L68-L98) · [configs/sample_cartesian.yml#L1-L12](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/configs/sample_cartesian.yml#L1-L12) · [README.md#L33-L53](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/README.md#L33-L53) · [gen_from_pdb.py#L26-L42](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/gen_from_pdb.py#L26-L42)

**Model weights** · File listed

The ZIP directory for surfgen_ckpt.zip contains cartesian_val_158.pt, matching this variant’s sampling YAML.

[Zenodo 11119040 · ZIP directory](https://zenodo.org/records/11119040) · [configs/sample_cartesian.yml#L9-L12](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/configs/sample_cartesian.yml#L9-L12) · [README.md#L53](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/README.md#L53)

**Dataset split** · Code inspected

The cartesian (GeomGNN) YAML names the CrossDocked test partition and split_by_name.pt. The surface example runs on supplied files outside the split loader.

[configs/sample_cartesian.yml#L1-L11](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/configs/sample_cartesian.yml#L1-L11) · [README.md#L50-L55](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/README.md#L50-L55)

**Evaluation protocol** · Paper reports

The paper compares Vina scores, QED and synthetic accessibility. The exact docking mode for this variant was not isolated from the table label. The shared sampler discards very small, duplicate and disconnected outputs before saving. These output filters alone cannot establish the variant-specific scoring protocol.

[gen_from_pdb.py#L149-L163](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/gen_from_pdb.py#L149-L163) · [Results · molecular properties and geometry variants](https://pmc.ncbi.nlm.nih.gov/articles/PMC11575641/)


## fraggen-geomopt

**[FragGen · GeomOPT variant](https://qianrong0709.github.io/PocketLens/#/methods/fraggen?config=fraggen-geomopt)** · [Original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11575641/) · Checked 2026-12-24

**Inference entry** · Code inspected

gen_from_pdb.py reads the surface mesh and fragment database. The geomopt route takes the prediction type from the checkpoint. The geometry optimizer additionally builds a pocket from the receptor and reference SDF.

[gen_from_pdb.py#L68-L98](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/gen_from_pdb.py#L68-L98) · [configs/sample_geomopt.yml#L1-L12](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/configs/sample_geomopt.yml#L1-L12) · [README.md#L33-L53](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/README.md#L33-L53) · [gen_from_pdb.py#L26-L42](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/gen_from_pdb.py#L26-L42)

**Model weights** · File listed

The ZIP directory for surfgen_ckpt.zip contains freq0_val_90.pt, matching this variant’s sampling YAML.

[Zenodo 11119040 · ZIP directory](https://zenodo.org/records/11119040) · [configs/sample_geomopt.yml#L9-L12](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/configs/sample_geomopt.yml#L9-L12) · [README.md#L53](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/README.md#L53)

**Dataset split** · Code inspected

The geomopt YAML names the CrossDocked test partition and split_by_name.pt. The surface example runs on supplied files outside the split loader.

[configs/sample_geomopt.yml#L1-L11](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/configs/sample_geomopt.yml#L1-L11) · [README.md#L50-L55](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/README.md#L50-L55)

**Evaluation protocol** · Paper reports

The paper compares Vina scores, QED and synthetic accessibility. The exact docking mode for this variant was not isolated from the table label. The shared sampler discards very small, duplicate and disconnected outputs before saving. These output filters alone cannot establish the variant-specific scoring protocol.

[gen_from_pdb.py#L149-L163](https://github.com/OdinZhang/FragGen/blob/9feb4bd83a466f9bbe4f785f54b67832d88f3ce0/gen_from_pdb.py#L149-L163) · [Results · molecular properties and geometry variants](https://pmc.ncbi.nlm.nih.gov/articles/PMC11575641/)


## funcbind-small

**[FuncBind · Small-molecule branch](https://qianrong0709.github.io/PocketLens/#/methods/funcbind?config=funcbind-small)** · [Original paper](https://arxiv.org/abs/2511.15906) · Checked 2026-12-24

**Inference entry** · Code inspected

funcbind/sample_fb.py selects the small-molecule test loader with sample_fb_crossdocked.yaml (xdocked). The single-PDB example uses a separate configuration.

[funcbind/configs/sample_fb_crossdocked.yaml#L1-L22](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/configs/sample_fb_crossdocked.yaml#L1-L22) · [funcbind/sample_fb.py#L108-L118](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/sample_fb.py#L108-L118) · [README.md#L78-L88](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/README.md#L78-L88)

**Model weights** · File listed

Hugging Face lists nf_unified/model.pt and fb_unified/checkpoint.pth.tar. Both components are documented. The released data_test.pt is a dataset file.

[nf_unified and fb_unified directories](https://huggingface.co/mkirchmeyer/funcbind/tree/main) · [README.md#L73-L76](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/README.md#L73-L76)

**Dataset split** · Code inspected

Preprocessing exports train and test tensors from split_by_name.pt. The loader shuffles data_train.pt with seed 1234 and reserves the last 100 for validation. Test uses data_test.pt. The paper reports 99,900 / 100 / 100. The resulting IDs were not reconstructed.

[funcbind/dataset/dataset_crossdocked.py#L13-L31](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/dataset/dataset_crossdocked.py#L13-L31) · [funcbind/dataset/preprocess_crossdocked.py#L111-L115](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/dataset/preprocess_crossdocked.py#L111-L115) · [p. 6, CrossDocked2020 experiments](https://arxiv.org/abs/2511.15906) · [funcbind/dataset/preprocess_crossdocked.py#L104-L115](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/dataset/preprocess_crossdocked.py#L104-L115)

**Evaluation protocol** · Code inspected

The CrossDocked evaluator extracts score_only and minimize for vina_score and vina_full. It also reads dock for vina_full or vina_dock. The aggregate script filters score and minimum values above 15 separately. The same cutoff is absent from the dock branch. The paper also reports strain and clashes.

[funcbind/metrics/metrics_crossdocked.py#L58-L78](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/metrics/metrics_crossdocked.py#L58-L78) · [funcbind/utils/evaluation/docking_vina.py#L189-L208](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/utils/evaluation/docking_vina.py#L189-L208) · [funcbind/metrics/aggregate_metrics.py#L75-L98](https://github.com/prescient-design/funcbind/blob/fe6c715ffaba1d42665ef7aea31079115e9b89b4/funcbind/metrics/aggregate_metrics.py#L75-L98) · [pp. 6–7, small-molecule metrics and Table 1](https://arxiv.org/abs/2511.15906)


## graphbp-atom

**[GraphBP · Atom placement in a specified site](https://qianrong0709.github.io/PocketLens/#/methods/graphbp?config=graphbp-atom)** · [Original paper](https://proceedings.mlr.press/v162/liu22m.html) · Checked 2026-12-24

**Inference entry** · Code inspected

GraphBP/main_gen.py enables known_binding_site. Runner.generate reads the receptor and a ligand to define the site from its center. The default runner requires selected_test_targets.types.

[GraphBP/runner.py#L111-L162](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/runner.py#L111-L162) · [GraphBP/main_gen.py#L7-L31](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_gen.py#L7-L31)

**Model weights** · File listed

GraphBP/trained_model/model_33.pth is in the repository and main_gen.py requests epoch 33.

[GraphBP/trained_model/model_33.pth](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/trained_model/model_33.pth) · [GraphBP/main_gen.py#L22-L30](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_gen.py#L22-L30)

**Dataset split** · Partial evidence

CrossDocked2020 uses LiGAN-style train0/test0 files with a corrected training list. The selected_test_targets.types subset referenced by the runner was not located in the tree. The setup script retrieves train0 and test0. Those files alone do not resolve the selected subset.

[GraphBP/download_data.sh#L9-L15](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/download_data.sh#L9-L15) · [README.md#L25-L35](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/README.md#L25-L35) · [GraphBP/runner.py#L111-L121](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/runner.py#L111-L121) · [p. 7, dataset and settings](https://proceedings.mlr.press/v162/liu22m.html)

**Evaluation protocol** · Code inspected

main_eval.py counts chemical validity after bond assignment and before optional UFF. The default enables ligand-only UFF and can skip failed minimizations. The paper’s subsequent Gnina minimization and CNN scoring remain paper-level evidence.

[GraphBP/main_eval.py#L125-L149](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_eval.py#L125-L149) · [GraphBP/main_eval.py#L19-L21](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_eval.py#L19-L21) · [p. 7, evaluation metrics](https://proceedings.mlr.press/v162/liu22m.html) · [GraphBP/main_gen.py#L16-L31](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_gen.py#L16-L31) · [GraphBP/main_eval.py#L175-L190](https://github.com/divelab/GraphBP/blob/c5a2a2a1a5781d471754ed091ce4f79d15c5e341/GraphBP/main_eval.py#L175-L190)


## ipdiff-prior

**[IPDiff · Learned interaction prior](https://qianrong0709.github.io/PocketLens/#/methods/ipdiff?config=ipdiff-prior)** · [Original paper](https://openreview.net/forum?id=qH9nrMNTIW) · Checked 2026-12-21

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

**[IRDiff · Retrieved ligand references](https://qianrong0709.github.io/PocketLens/#/methods/irdiff?config=irdiff-retrieval)** · [Original paper](https://proceedings.mlr.press/v235/huang24ab.html) · Checked 2026-12-21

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

**[KGDiff · Knowledge-guided diffusion](https://qianrong0709.github.io/PocketLens/#/methods/kgdiff?config=kgdiff-guided)** · [Original paper](https://doi.org/10.1093/bib/bbad435) · Checked 2026-12-21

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


## ligan-prior

**[LiGAN · Prior sampling in a receptor grid](https://qianrong0709.github.io/PocketLens/#/methods/ligan?config=ligan-prior)** · [Original paper](https://doi.org/10.1039/D1SC05976A) · Checked 2026-12-23

**Inference entry** · Code inspected

The generator separates prior and posterior via the prior flag. Paired inputs are still loaded. The example generate.config sets prior to false, so the prior route requires an override.

[ligan/generating.py#L186-L213](https://github.com/mattragoza/LiGAN/blob/593ebe6b2dd77394047c98dd440e3e89418e42c1/ligan/generating.py#L186-L213) · [config/generate.config#L55-L62](https://github.com/mattragoza/LiGAN/blob/593ebe6b2dd77394047c98dd440e3e89418e42c1/config/generate.config#L55-L62) · [README.md#L93-L98](https://github.com/mattragoza/LiGAN/blob/593ebe6b2dd77394047c98dd440e3e89418e42c1/README.md#L93-L98)

**Model weights** · File listed

The author download script points to the iteration 1,000,000 generator state named in the config. The server returned its file metadata.

[Generator state · binary file](https://bits.csb.pitt.edu/files/train6_CVAE2_0_p0_4.0_4.0_k200_d_1.6_r0_n_4.0_65_iter_1000000.gen_model_state) · [download_weights.sh](https://github.com/mattragoza/LiGAN/blob/593ebe6b2dd77394047c98dd440e3e89418e42c1/download_weights.sh) · [config/generate.config#L40-L42](https://github.com/mattragoza/LiGAN/blob/593ebe6b2dd77394047c98dd440e3e89418e42c1/config/generate.config#L40-L42)

**Dataset split** · Code inspected

The data script fetches CrossDocked2020 v1.1 fold 0 low-RMSD lists. The generation config selects selected_test_targets.types rather than the entire test fold.

[download_data.sh#L3-L13](https://github.com/mattragoza/LiGAN/blob/593ebe6b2dd77394047c98dd440e3e89418e42c1/download_data.sh#L3-L13) · [config/generate.config#L8-L11](https://github.com/mattragoza/LiGAN/blob/593ebe6b2dd77394047c98dd440e3e89418e42c1/config/generate.config#L8-L11) · [data/crossdock2020/selected_test_targets.types](https://github.com/mattragoza/LiGAN/blob/593ebe6b2dd77394047c98dd440e3e89418e42c1/data/crossdock2020/selected_test_targets.types)

**Evaluation protocol** · Code inspected

The example enables atom fitting, UFF minimization and GNINA minimization, including the real ligand. These postprocessing flags apply independently of the prior switch.

[config/generate.config#L55-L69](https://github.com/mattragoza/LiGAN/blob/593ebe6b2dd77394047c98dd440e3e89418e42c1/config/generate.config#L55-L69)


## lingo3dmol-tokens

**[Lingo3DMol · Contact-aware 3D tokens](https://qianrong0709.github.io/PocketLens/#/methods/lingo3dmol?config=lingo3dmol-tokens)** · [Original paper](https://doi.org/10.1038/s42256-023-00775-6) · Checked 2026-12-24

**Inference entry** · Code inspected

run.sh launches inference/inference_avoid_clash.py with datasets/dude_files. Supply the unzipped DUD-E pockets, contact predictor and token generator.

[run.sh](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/run.sh) · [inference/inference_avoid_clash.py#L365-L379](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/inference/inference_avoid_clash.py#L365-L379) · [readme.md#L22-L37](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/readme.md#L22-L37)

**Model weights** · File listed

The author links for contact.pkl and gen_mol.pkl both returned HTTP 200 and binary file metadata (199,998,566 and 199,976,261 bytes). The README supplies checksums. File contents and checksums were not tested.

[checkpoint/readme.md](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/checkpoint/readme.md) · [inference/inference_avoid_clash.py#L367-L370](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/inference/inference_avoid_clash.py#L367-L370)

**Dataset split** · Code inspected

The example passes datasets/dude_files to the inference loop. That manifest lists 101 distinct paths. The paper reports retaining 9,024 PDB IDs after the MMseqs2 similarity filter against DUD-E. The fine-tuning exclusion list has not been reconstructed.

[run.sh#L1-L4](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/run.sh#L1-L4) · [datasets/dude_files#L1-L101](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/datasets/dude_files#L1-L101) · [inference/inference_avoid_clash.py#L320-L342](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/inference/inference_avoid_clash.py#L320-L342) · [Datasets and baselines](https://doi.org/10.1038/s42256-023-00775-6) · [datasets/dude_files](https://github.com/stonewiseAIDrugDesign/Lingo3DMol/blob/15de885feaa9cffc26cdf4ce113726ecdacbe06f/datasets/dude_files)

**Evaluation protocol** · Paper reports

Report Glide SP in-place, min-in-place and redocking separately. Compare conformational strain and recovery of known actives separately from docking.

[Evaluation metrics, binding pose evaluation and active recovery](https://doi.org/10.1038/s42256-023-00775-6)


## molcode-sbdd

**[MolCode · Joint topology and coordinates](https://qianrong0709.github.io/PocketLens/#/methods/molcode?config=molcode-sbdd)** · [Original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10411624/) · Checked 2026-12-24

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


## molcraft-pdb

**[MolCRAFT · Whole PDB + SDF wrapper](https://qianrong0709.github.io/PocketLens/#/methods/molcraft?config=molcraft-pdb)** · [Original paper](https://proceedings.mlr.press/v235/qu24a.html) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_for_pocket.py extracts the binding site using the ligand and defaults to the atom-count prior. A reference-defined site does not imply reference-sized sampling.

[MolCRAFT/sample_for_pocket.py#L42-L67](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/MolCRAFT/sample_for_pocket.py#L42-L67) · [MolCRAFT/sample_for_pocket.py#L98-L122](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/MolCRAFT/sample_for_pocket.py#L98-L122)

**Model weights** · File listed

The GenSI model card links a checkpoint named molcraft_epoch26-val_loss5.96-mol_stable0.95-complete0.97.ckpt. The wrapper defaults to a local last.ckpt.

[GenSI/MolCRAFT · model files](https://huggingface.co/GenSI/MolCRAFT/tree/main) · [README.md#L4](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/README.md#L4) · [MolCRAFT/sample_for_pocket.py#L98-L100](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/MolCRAFT/sample_for_pocket.py#L98-L100)

**Dataset split** · Code inspected

The default benchmark configuration selects the v1.1 RMSD-filtered pocket10 data and pose split. A custom PDB/SDF pair bypasses benchmark membership.

[MolCRAFT/configs/default.yaml#L63-L70](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/MolCRAFT/configs/default.yaml#L63-L70) · [MolCRAFT/README.md#L61-L69](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/MolCRAFT/README.md#L61-L69)

**Evaluation protocol** · Code inspected

The PDB wrapper’s Metrics.vina_dock runs score_only, minimize and dock at exhaustiveness 16. The separate benchmark evaluator gates the final search on its mode.

[MolCRAFT/sample_for_pocket.py#L150-L174](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/MolCRAFT/sample_for_pocket.py#L150-L174) · [MolCRAFT/core/evaluation/metrics.py#L94-L106](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/MolCRAFT/core/evaluation/metrics.py#L94-L106)


## neat-pocket-atom

**[NEAT-POCKET · Hydrogen-aware atom generation](https://qianrong0709.github.io/PocketLens/#/methods/neat-pocket?config=neat-pocket-atom)** · [Original paper](https://arxiv.org/abs/2609.05097) · Checked 2026-12-24

**Inference entry** · Code inspected

scripts/generation_from_pdb.py reads a protein and a reference ligand for site definition and centering. The provided configuration selects SPINDR and leaves fragment_path empty.

[scripts/generation_from_pdb.py#L670-L695](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/generation_from_pdb.py#L670-L695) · [scripts/config_files/config_generation_from_pdb.yaml#L1-L18](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/config_files/config_generation_from_pdb.yaml#L1-L18)

**Model weights** · File listed

Figshare lists trained_models.zip separately from generated_data.zip. The default configuration selects the SPINDR generator and a bond predictor. The archive inventory does not validate either model.

[Figshare record 33426877, trained_models.zip](https://doi.org/10.6084/m9.figshare.33426877) · [scripts/config_files/config_generation_from_pdb.yaml#L8-L18](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/config_files/config_generation_from_pdb.yaml#L8-L18) · [README.md#L47-L53](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/README.md#L47-L53)

**Dataset split** · Code inspected

The SPINDR loader selects distinct processed files by split name. The paper reports 35,333 / 68 / 223 pairs after filtering. The CrossDocked counts of 94,981 / 5,000 / 100 belong to a separate experiment. Exact membership was not checked.

[src/neat/dataset/dataset_spindr.py#L182-L201](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/src/neat/dataset/dataset_spindr.py#L182-L201) · [src/neat/dataset/dataset_spindr.py#L231-L246](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/src/neat/dataset/dataset_spindr.py#L231-L246) · [scripts/config_files/config_evaluation.yaml#L1-L3](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/config_files/config_evaluation.yaml#L1-L3) · [Section 4.1, SPINDR and CrossDocked](https://arxiv.org/abs/2609.05097) · [scripts/config_files/config_generation_from_pdb.yaml#L7-L10](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/config_files/config_generation_from_pdb.yaml#L7-L10)

**Evaluation protocol** · Code inspected

When compute_vina is enabled the evaluator calls Gnina twice on the generated and reference ligands, marks minimized outputs with _min and retains input-pose scores separately. The paper specifies v1.1 and separate PoseCheck metrics. The executable version was not tested.

[scripts/evaluation.py#L876-L887](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/evaluation.py#L876-L887) · [src/neat/utils/sbdd_metrics.py#L18-L50](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/src/neat/utils/sbdd_metrics.py#L18-L50) · [p. 7, metrics and supplementary evaluation](https://arxiv.org/abs/2609.05097) · [scripts/config_files/config_evaluation.yaml#L1-L14](https://github.com/molinfo-vienna/NEAT-POCKET/blob/7414f83c6ead18b57120394972dc00ddef7bb0c8/scripts/config_files/config_evaluation.yaml#L1-L14)


## nucleusdiff-pocket

**[NucleusDiff · Prepared pocket with manifold constraints](https://qianrong0709.github.io/PocketLens/#/methods/nucleusdiff?config=nucleusdiff-pocket)** · [Original paper](https://doi.org/10.1073/pnas.2415666122) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_for_specific_protein.py parses a prepared PDB. The CrossDocked batch script is a different entry point.

[sample_for_specific_protein.py#L18-L40](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/sample_for_specific_protein.py#L18-L40) · [sample_for_specific_protein.py#L76-L82](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/sample_for_specific_protein.py#L76-L82)

**Model weights** · File listed

The model hub lists model/nucleusdiff_pretrained_model.pt alongside the data. The sampling script names the same file.

[LiangYan3612/NucleusDiff · files](https://huggingface.co/LiangYan3612/NucleusDiff/tree/main) · [sample_for_specific_protein.py#L33-L39](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/sample_for_specific_protein.py#L33-L39) · [README.md#L90-L97](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/README.md#L90-L97)

**Dataset split** · Code inspected

The release names a manifold-specific pose split. The batch sampler reads the split from checkpoint configuration. The preprocessing script defaults to a shorter pose filename.

[sample_for_crossdock.py#L151-L159](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/sample_for_crossdock.py#L151-L159) · [crossdock_data_preparation/step3_split_pl_dataset.py#L40-L56](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/crossdock_data_preparation/step3_split_pl_dataset.py#L40-L56) · [README.md#L93-L97](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/README.md#L93-L97) · [Data and reference split files](https://huggingface.co/LiangYan3612/NucleusDiff/tree/main)

**Evaluation protocol** · Code inspected

The general evaluator defaults to vina_dock, including scoring, minimization and redocking at exhaustiveness 16. A separate collision evaluator ranks distances and applies atom-pair thresholds.

[evaluation/evaluate_for_crossdock_on_general_metrics.py#L72-L75](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/evaluation/evaluate_for_crossdock_on_general_metrics.py#L72-L75) · [evaluation/evaluate_for_crossdock_on_general_metrics.py#L151-L169](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/evaluation/evaluate_for_crossdock_on_general_metrics.py#L151-L169) · [evaluation/evaluate_for_crossdock_on_collision_metrics.py#L67-L81](https://github.com/yanliang3612/NucleusDiff/blob/349d7a2ed6193b154fbd68fc9f46a88d51702ad7/evaluation/evaluate_for_crossdock_on_collision_metrics.py#L67-L81)


## omtra-center

**[OMTRA · Pocket center](https://qianrong0709.github.io/PocketLens/#/methods/omtra?config=omtra-center)** · [Original paper](https://arxiv.org/abs/2512.05080) · Checked 2026-12-23

**Inference entry** · Code inspected

The CLI accepts a box center and length for the fixed-receptor task. The pocket definition is independent of the ligand atom-count controls.

[cli.py#L180-L200](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L180-L200) · [cli.py#L315-L344](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L315-L344) · [cli.py#L109-L124](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L109-L124)

**Model weights** · File listed

The v0.1 checksum manifest lists gnn_prot_cond_2026-02-26_14-57-948005/checkpoints/last.ckpt. The fixed-protein task is documented for both v0 and v0.1. The latter needs explicit selection.

[v0.1 weight manifest](https://bits.csb.pitt.edu/files/OMTRA/omtra_v0.1_weights/SHA256SUMS) · [readme.md#L143-L166](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/readme.md#L143-L166)

**Dataset split** · Code inspected

The fixed CrossDocked task config selects CrossDocked. Its pipeline distinguishes internal .types lists from external split_by_name.pt. The CLI defaults to validation, while the evaluation pipeline defaults to PLINDER test.

[configs/task_group/fixed_crossdocked.yaml#L23-L27](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/configs/task_group/fixed_crossdocked.yaml#L23-L27) · [omtra_pipelines/crossdocked_dataset/README.md#L3-L16](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/crossdocked_dataset/README.md#L3-L16) · [cli.py#L91-L95](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L91-L95) · [omtra_pipelines/docking_eval/docking_eval.py#L58-L65](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/docking_eval.py#L58-L65)

**Evaluation protocol** · Code inspected

The evaluation pipeline calls GNINA 1.3.2 with score_only and minimize in separate invocations. The module can be disabled. These calls do not perform a fresh search.

[omtra_pipelines/docking_eval/docking_eval.py#L124-L159](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/docking_eval.py#L124-L159) · [omtra_pipelines/docking_eval/docking_eval.py#L184-L195](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/docking_eval.py#L184-L195) · [omtra_pipelines/docking_eval/readme.md#L56-L65](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/readme.md#L56-L65)


## omtra-ref

**[OMTRA · Reference ligand](https://qianrong0709.github.io/PocketLens/#/methods/omtra?config=omtra-ref)** · [Original paper](https://arxiv.org/abs/2512.05080) · Checked 2026-12-23

**Inference entry** · Code inspected

The CLI accepts a pocket ligand file and computes the site center from its coordinates. The pocket definition is independent of the ligand atom-count controls.

[cli.py#L180-L200](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L180-L200) · [cli.py#L315-L344](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L315-L344) · [cli.py#L109-L124](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L109-L124)

**Model weights** · File listed

The v0.1 checksum manifest lists gnn_prot_cond_2026-02-26_14-57-948005/checkpoints/last.ckpt. The fixed-protein task is documented for both v0 and v0.1. The latter needs explicit selection.

[v0.1 weight manifest](https://bits.csb.pitt.edu/files/OMTRA/omtra_v0.1_weights/SHA256SUMS) · [readme.md#L143-L166](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/readme.md#L143-L166)

**Dataset split** · Code inspected

The fixed CrossDocked task config selects CrossDocked. Its pipeline distinguishes internal .types lists from external split_by_name.pt. The CLI defaults to validation, while the evaluation pipeline defaults to PLINDER test.

[configs/task_group/fixed_crossdocked.yaml#L23-L27](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/configs/task_group/fixed_crossdocked.yaml#L23-L27) · [omtra_pipelines/crossdocked_dataset/README.md#L3-L16](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/crossdocked_dataset/README.md#L3-L16) · [cli.py#L91-L95](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L91-L95) · [omtra_pipelines/docking_eval/docking_eval.py#L58-L65](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/docking_eval.py#L58-L65)

**Evaluation protocol** · Code inspected

The evaluation pipeline calls GNINA 1.3.2 with score_only and minimize in separate invocations. The module can be disabled. These calls do not perform a fresh search.

[omtra_pipelines/docking_eval/docking_eval.py#L124-L159](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/docking_eval.py#L124-L159) · [omtra_pipelines/docking_eval/docking_eval.py#L184-L195](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/docking_eval.py#L184-L195) · [omtra_pipelines/docking_eval/readme.md#L56-L65](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/readme.md#L56-L65)


## omtra-residues

**[OMTRA · Specified residues](https://qianrong0709.github.io/PocketLens/#/methods/omtra?config=omtra-residues)** · [Original paper](https://arxiv.org/abs/2512.05080) · Checked 2026-12-23

**Inference entry** · Code inspected

The CLI accepts residue identifiers and derives the center from selected protein atoms. The pocket definition is independent of the ligand atom-count controls.

[cli.py#L180-L200](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L180-L200) · [cli.py#L315-L344](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L315-L344) · [cli.py#L109-L124](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L109-L124)

**Model weights** · File listed

The v0.1 checksum manifest lists gnn_prot_cond_2026-02-26_14-57-948005/checkpoints/last.ckpt. The fixed-protein task is documented for both v0 and v0.1. The latter needs explicit selection.

[v0.1 weight manifest](https://bits.csb.pitt.edu/files/OMTRA/omtra_v0.1_weights/SHA256SUMS) · [readme.md#L143-L166](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/readme.md#L143-L166)

**Dataset split** · Code inspected

The fixed CrossDocked task config selects CrossDocked. Its pipeline distinguishes internal .types lists from external split_by_name.pt. The CLI defaults to validation, while the evaluation pipeline defaults to PLINDER test.

[configs/task_group/fixed_crossdocked.yaml#L23-L27](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/configs/task_group/fixed_crossdocked.yaml#L23-L27) · [omtra_pipelines/crossdocked_dataset/README.md#L3-L16](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/crossdocked_dataset/README.md#L3-L16) · [cli.py#L91-L95](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/cli.py#L91-L95) · [omtra_pipelines/docking_eval/docking_eval.py#L58-L65](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/docking_eval.py#L58-L65)

**Evaluation protocol** · Code inspected

The evaluation pipeline calls GNINA 1.3.2 with score_only and minimize in separate invocations. The module can be disabled. These calls do not perform a fresh search.

[omtra_pipelines/docking_eval/docking_eval.py#L124-L159](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/docking_eval.py#L124-L159) · [omtra_pipelines/docking_eval/docking_eval.py#L184-L195](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/docking_eval.py#L184-L195) · [omtra_pipelines/docking_eval/readme.md#L56-L65](https://github.com/gnina/OMTRA/blob/fe31dc7c6e05545a83a628871240b91803ef3f14/omtra_pipelines/docking_eval/readme.md#L56-L65)


## paflow-volume

**[PAFlow · Supplied volume and area](https://qianrong0709.github.io/PocketLens/#/methods/paflow?config=paflow-volume)** · [Original paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/afe1aa79e5eea7955f553c61a307273e-Abstract-Conference.html) · Checked 2026-12-23

**Inference entry** · Code inspected

The pocket wrapper combines supplied volume and area with atom count and pocket size. The numeric defaults are example descriptors, not measurements of an arbitrary input.

[scripts/sample_for_pocket.py#L148-L157](https://github.com/CMACH508/PAFlow/blob/4c93b407bca6b0044e5ab4eb9cc8963c31aced11/scripts/sample_for_pocket.py#L148-L157) · [scripts/sample_for_pocket.py#L201-L213](https://github.com/CMACH508/PAFlow/blob/4c93b407bca6b0044e5ab4eb9cc8963c31aced11/scripts/sample_for_pocket.py#L201-L213)

**Model weights** · File listed

The author folder lists pretrained_models.zip. The YAML requests pretrained_flow.pt and atom_num_model.pt. The archive contents were not independently matched.

[pretrained_models.zip](https://drive.google.com/drive/folders/1tBVDMckeuiTmWsuAdFjA__p8mzHorHmA) · [configs/sampling_guide.yml#L1-L3](https://github.com/CMACH508/PAFlow/blob/4c93b407bca6b0044e5ab4eb9cc8963c31aced11/configs/sampling_guide.yml#L1-L3) · [README.md#L14-L17](https://github.com/CMACH508/PAFlow/blob/4c93b407bca6b0044e5ab4eb9cc8963c31aced11/README.md#L14-L17)

**Dataset split** · Code inspected

The preprocessing script maps split_by_name.pt to a pose split. The guided test script explicitly sets the pose split in the loaded configuration.

[scripts/data_preparation/split_pl_dataset.py#L41-L57](https://github.com/CMACH508/PAFlow/blob/4c93b407bca6b0044e5ab4eb9cc8963c31aced11/scripts/data_preparation/split_pl_dataset.py#L41-L57) · [scripts/sample_flow_VP_guide.py#L151-L161](https://github.com/CMACH508/PAFlow/blob/4c93b407bca6b0044e5ab4eb9cc8963c31aced11/scripts/sample_flow_VP_guide.py#L151-L161)

**Evaluation protocol** · Code inspected

vina_score runs both score_only and minimize. vina_dock adds a docking search. The batch evaluator defaults to vina_dock and exhaustiveness 16.

[scripts/evaluate_diffusion.py#L46-L50](https://github.com/CMACH508/PAFlow/blob/4c93b407bca6b0044e5ab4eb9cc8963c31aced11/scripts/evaluate_diffusion.py#L46-L50) · [scripts/evaluate_diffusion.py#L110-L127](https://github.com/CMACH508/PAFlow/blob/4c93b407bca6b0044e5ab4eb9cc8963c31aced11/scripts/evaluate_diffusion.py#L110-L127)


## pidiff-denovo

**[PIDiff · Physics-informed generation](https://qianrong0709.github.io/PocketLens/#/methods/pidiff?config=pidiff-denovo)** · [Original paper](https://www.sciencedirect.com/science/article/pii/S0010482524009508) · Checked 2026-12-24

**Inference entry** · Code inspected

sample_diffusion.py reads the dataset configuration from the checkpoint and selects the test record by data_id. The YAML requests the atom-count prior.

[scripts/sample_diffusion.py#L135-L166](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/scripts/sample_diffusion.py#L135-L166) · [configs/sampling.yml#L1-L9](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/configs/sampling.yml#L1-L9)

**Model weights** · Unverified

The sample YAML points to a local logs directory. PIDiff_vina_docked.pt is a sampling result. No released generator checkpoint was confirmed. The linked checkpoint request provides no official file listing.

[Issue 3 · user report](https://github.com/hello-maker/PIDiff/issues/3) · [configs/sampling.yml#L1-L3](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/configs/sampling.yml#L1-L3) · [sampling_results/PIDiff_vina_docked.pt](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/sampling_results/PIDiff_vina_docked.pt) · [README.md#L82-L94](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/README.md#L82-L94)

**Dataset split** · Code inspected

The split script maps split_by_name.pt to crossdocked_pocket10_pose_split.pt. Training selects the mapped file. The missing checkpoint prevents checking its embedded data settings.

[scripts/data_preparation/split_pl_dataset.py#L40-L62](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/scripts/data_preparation/split_pl_dataset.py#L40-L62) · [configs/training.yml#L1-L6](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/configs/training.yml#L1-L6) · [README.md#L67-L76](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/README.md#L67-L76)

**Evaluation protocol** · Code inspected

vina_score runs both score_only and minimize. vina_dock adds a docking search. The README selects vina_score. Default exhaustiveness is 16.

[scripts/evaluate_diffusion.py#L42-L46](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/scripts/evaluate_diffusion.py#L42-L46) · [scripts/evaluate_diffusion.py#L130-L147](https://github.com/hello-maker/PIDiff/blob/1dee52dc4c999abb175d41c0ceda8c29f62908d7/scripts/evaluate_diffusion.py#L130-L147)


## pilot-base

**[PILOT · Pocket-conditioned / unguided](https://qianrong0709.github.io/PocketLens/#/methods/pilot?config=pilot-base)** · [Original paper](https://doi.org/10.1039/D4SC03523B) · Checked 2026-12-24

**Inference entry** · Code inspected

generate_ligands_multi.py reads processed files keyed by an SDF name, including the receptor and residue list. Classifier guidance and importance sampling are off by default.

[experiments/generate_ligands_multi.py#L218-L244](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/generate_ligands_multi.py#L218-L244) · [experiments/generate_ligands_multi.py#L688-L712](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/generate_ligands_multi.py#L688-L712) · [README.md#L88-L102](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/README.md#L88-L102)

**Model weights** · Unverified

The checkpoint section remains a placeholder. The CLI contains a machine-local model path. The linked checkpoint request provides no official file listing.

[Issue 5 · user report](https://github.com/jule-c/PILOT/issues/5) · [README.md#L84-L88](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/README.md#L84-L88) · [experiments/generate_ligands_multi.py#L631-L636](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/generate_ligands_multi.py#L631-L636)

**Dataset split** · Code inspected

The CrossDocked preprocessor reads split_by_name.pt. It samples 300 training examples for validation, so validation overlaps training. The test partition is separate.

[experiments/data/ligand/process_crossdocked.py#L392-L403](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/data/ligand/process_crossdocked.py#L392-L403)

**Evaluation protocol** · Code inspected

docking_multi.py defaults to qvina2. The Vina branches calculate score and minimization, with search added for vina_dock. Generation-time docking filters are optional.

[experiments/docking_multi.py#L349-L354](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/docking_multi.py#L349-L354) · [experiments/docking_multi.py#L93-L112](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/docking_multi.py#L93-L112) · [experiments/docking_multi.py#L425-L449](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/docking_multi.py#L425-L449) · [experiments/generate_ligands_multi.py#L368-L387](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/generate_ligands_multi.py#L368-L387)


## pilot-guided

**[PILOT · Multi-objective guidance](https://qianrong0709.github.io/PocketLens/#/methods/pilot?config=pilot-guided)** · [Original paper](https://doi.org/10.1039/D4SC03523B) · Checked 2026-12-24

**Inference entry** · Code inspected

generate_ligands_multi.py reads processed files keyed by an SDF name, including the receptor and residue list. Property guidance and importance sampling have separate switches and model dependencies.

[experiments/generate_ligands_multi.py#L218-L244](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/generate_ligands_multi.py#L218-L244) · [experiments/generate_ligands_multi.py#L688-L712](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/generate_ligands_multi.py#L688-L712) · [README.md#L88-L102](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/README.md#L88-L102)

**Model weights** · Unverified

The checkpoint section remains a placeholder. No matched generator and guidance predictor bundle was established. The linked checkpoint request provides no official file listing.

[Issue 4 · user report](https://github.com/jule-c/PILOT/issues/4) · [README.md#L84-L88](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/README.md#L84-L88) · [experiments/generate_ligands_multi.py#L631-L636](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/generate_ligands_multi.py#L631-L636)

**Dataset split** · Code inspected

The CrossDocked preprocessor reads split_by_name.pt. It samples 300 training examples for validation, so validation overlaps training. The test partition is separate.

[experiments/data/ligand/process_crossdocked.py#L392-L403](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/data/ligand/process_crossdocked.py#L392-L403)

**Evaluation protocol** · Code inspected

docking_multi.py defaults to qvina2. The Vina branches calculate score and minimization, with search added for vina_dock. Generation-time docking filters are optional.

[experiments/docking_multi.py#L349-L354](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/docking_multi.py#L349-L354) · [experiments/docking_multi.py#L93-L112](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/docking_multi.py#L93-L112) · [experiments/docking_multi.py#L425-L449](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/docking_multi.py#L425-L449) · [experiments/generate_ligands_multi.py#L368-L387](https://github.com/jule-c/PILOT/blob/0919b13fee42b550632c0e6a50f25cb570026c8a/experiments/generate_ligands_multi.py#L368-L387)


## pmdm-denovo

**[PMDM · De novo / dual diffusion](https://qianrong0709.github.io/PocketLens/#/methods/pmdm?config=pmdm-denovo)** · [Original paper](https://www.nature.com/articles/s41467-024-46569-1) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_for_pdb.py accepts a receptor pocket, masks the ligand and uses num_atom. An optional SDF is parsed separately.

[sample_for_pdb.py#L197-L210](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/sample_for_pdb.py#L197-L210) · [sample_for_pdb.py#L275-L285](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/sample_for_pdb.py#L275-L285) · [sample_for_pdb.py#L317-L327](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/sample_for_pdb.py#L317-L327) · [README.md#L100-L109](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/README.md#L100-L109)

**Model weights** · File listed

Zenodo lists 500.pt alongside the data and results. The fragment example passes 500.pt explicitly.

[Zenodo 10630921 · 500.pt](https://zenodo.org/records/10630921) · [README.md#L111-L135](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/README.md#L111-L135)

**Dataset split** · Code inspected

The crossdock training config selects split_by_name.pt. Zenodo lists that partition and crossdocked_pocket10.tar.gz. Custom targets are not automatically held out.

[configs/crossdock_epoch.yml#L67-L71](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/configs/crossdock_epoch.yml#L67-L71) · [Release files](https://zenodo.org/records/10630921)

**Evaluation protocol** · Code inspected

The released QVinaDockingTask invokes qvina2.1 and parses docked outputs. This identifies the helper, without assigning it to every published table.

[evaluation/docking.py#L130-L152](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/evaluation/docking.py#L130-L152) · [evaluation/docking.py#L185-L191](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/evaluation/docking.py#L185-L191)


## pmdm-lead

**[PMDM · Lead optimization / seed fragment](https://qianrong0709.github.io/PocketLens/#/methods/pmdm?config=pmdm-lead)** · [Original paper](https://www.nature.com/articles/s41467-024-46569-1) · Checked 2026-12-24

**Inference entry** · Code inspected

sample_frag.py accepts a pocket, ligand file and keep_index for the seed. The sampler receives a fragment mask and an atom count.

[sample_frag.py#L99-L116](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/sample_frag.py#L99-L116) · [sample_frag.py#L218-L265](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/sample_frag.py#L218-L265) · [README.md#L110-L135](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/README.md#L110-L135)

**Model weights** · File listed

Zenodo lists 500.pt alongside the data and results. The fragment example passes 500.pt explicitly.

[Zenodo 10630921 · 500.pt](https://zenodo.org/records/10630921) · [README.md#L111-L135](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/README.md#L111-L135)

**Dataset split** · Partial evidence

The fragment README names 2VUK while the parser defaults to 4yhj. The training split is documented. Neither example establishes the lead study test cohort.

[sample_frag.py#L100-L108](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/sample_frag.py#L100-L108) · [README.md#L110-L135](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/README.md#L110-L135) · [configs/crossdock_epoch.yml#L67-L71](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/configs/crossdock_epoch.yml#L67-L71) · [Release files](https://zenodo.org/records/10630921)

**Evaluation protocol** · Code inspected

The fragment route computes SA and QED per reconstructed molecule. It logs mean SA. Its mean QED and Vina logging lines are commented out. The paper’s CDK2 follow-up and the de novo docking benchmark are separate from this code path.

[sample_frag.py#L325-L333](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/sample_frag.py#L325-L333) · [sample_frag.py#L360-L369](https://github.com/Layne-Huang/PMDM/blob/726a38477d0f3866977699d842202f0f1b01d9cd/sample_frag.py#L360-L369) · [Lead optimization experiments · CDK2](https://www.nature.com/articles/s41467-024-46569-1)


## pocket2mol-denovo

**[Pocket2Mol · De novo / atom growth](https://qianrong0709.github.io/PocketLens/#/methods/pocket2mol?config=pocket2mol-denovo)** · [Original paper](https://proceedings.mlr.press/v162/peng22b.html) · Checked 2026-12-23

**Inference entry** · Code inspected

sample.py selects a processed test example by data_id, masks the ligand and grows from the pocket. The reference-bearing test record is a preprocessing dependency.

[sample.py#L204-L242](https://github.com/pengxingang/Pocket2Mol/blob/836a0c4ce487297ad24bc54ac2ebd163de13242c/sample.py#L204-L242)

**Model weights** · File listed

The author folder lists pretrained_Pocket2Mol.pt, the basename in the sample configuration.

[ckpt folder](https://drive.google.com/drive/folders/1KfdOczjUPITPhIvCuBmnj4xFTV-iI2xB) · [ckpt/README.md](https://github.com/pengxingang/Pocket2Mol/blob/836a0c4ce487297ad24bc54ac2ebd163de13242c/ckpt/README.md) · [configs/sample.yml#L1-L10](https://github.com/pengxingang/Pocket2Mol/blob/836a0c4ce487297ad24bc54ac2ebd163de13242c/configs/sample.yml#L1-L10)

**Dataset split** · Code inspected

Sampling selects the test subset of crossdocked_pocket10 using split_by_name.pt. Training points to the same filename.

[configs/sample.yml#L1-L9](https://github.com/pengxingang/Pocket2Mol/blob/836a0c4ce487297ad24bc54ac2ebd163de13242c/configs/sample.yml#L1-L9) · [configs/train.yml#L67-L70](https://github.com/pengxingang/Pocket2Mol/blob/836a0c4ce487297ad24bc54ac2ebd163de13242c/configs/train.yml#L67-L70) · [sample.py#L204-L213](https://github.com/pengxingang/Pocket2Mol/blob/836a0c4ce487297ad24bc54ac2ebd163de13242c/sample.py#L204-L213)

**Evaluation protocol** · Code inspected

evaluate.py runs QVinaDockingTask. The qvina2 command searches a 20 Å cube with default exhaustiveness 16.

[evaluation/evaluate.py#L35-L45](https://github.com/pengxingang/Pocket2Mol/blob/836a0c4ce487297ad24bc54ac2ebd163de13242c/evaluation/evaluate.py#L35-L45) · [evaluation/docking.py#L134-L155](https://github.com/pengxingang/Pocket2Mol/blob/836a0c4ce487297ad24bc54ac2ebd163de13242c/evaluation/docking.py#L134-L155)


## pocketflow-denovo

**[PocketFlow · De novo / knowledge-guided flow](https://qianrong0709.github.io/PocketLens/#/methods/pocketflow?config=pocketflow-denovo)** · [Original paper](https://www.nature.com/articles/s42256-024-00808-8) · Checked 2026-12-24

**Inference entry** · Code inspected

main_generate.py requires a pocket PDB. The example uses a pre-extracted surface-marked pocket. Ligand-based extraction is upstream.

[main_generate.py#L19-L24](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/main_generate.py#L19-L24) · [main_generate.py#L45-L48](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/main_generate.py#L45-L48) · [README.md#L10-L15](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/README.md#L10-L15) · [README.md#L54-L64](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/README.md#L54-L64)

**Model weights** · File listed

The example uses ZINC-pretrained-255000.pt. PubChem-pretrained-315000.pt is also listed. The two checkpoints represent different pretraining sources.

[ckpt/ZINC-pretrained-255000.pt](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/ckpt/ZINC-pretrained-255000.pt) · [ckpt/PubChem-pretrained-315000.pt](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/ckpt/PubChem-pretrained-315000.pt) · [README.md#L10-L15](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/README.md#L10-L15)

**Dataset split** · Code inspected

The fine-tuning script opens crossdocked_pocket10.lmdb. The loader shuffles indices with seed 0, reserves 100 for validation and trains on the remainder. Pretraining uses a separate validation size. Test-set identity and LMDB order were not established.

[finetuning.py#L29-L31](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/finetuning.py#L29-L31) · [pocket_flow/utils/load_dataset.py#L86-L95](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/pocket_flow/utils/load_dataset.py#L86-L95) · [pretraining.py#L59-L63](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/pretraining.py#L59-L63) · [Training data files](https://zenodo.org/records/10142813) · [README.md#L67-L88](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/README.md#L67-L88) · [Data availability](https://www.nature.com/articles/s42256-024-00808-8)

**Evaluation protocol** · Code inspected

The generator reports validity as saved SMILES count divided by num_gen and uniqueness as distinct SMILES divided by saved count. The loop assigns mol only for truthy results and lacks a zero-count guard for uniqueness. Treat failed attempts carefully. This covers chemical metrics only. Docking and experimental endpoints remain separate.

[pocket_flow/generate.py#L348-L384](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/pocket_flow/generate.py#L348-L384) · [main_generate.py#L89-L94](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/main_generate.py#L89-L94) · [Abstract · target-specific validation](https://www.nature.com/articles/s42256-024-00808-8) · [README.md#L10-L15](https://github.com/Saoge123/PocketFlow/blob/a31a5a03f7d12e6e69af83bdf56d9b28ed936fc9/README.md#L10-L15)


## pocketxmol-center

**[PocketXMol · Coordinate-defined pocket](https://qianrong0709.github.io/PocketLens/#/methods/pocketxmol?config=pocketxmol-center)** · [Original paper](https://doi.org/10.1016/j.cell.2026.01.003) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_use.py makes a coordinate placeholder for the pocket crop. The example also sets a separate denoising center. A reference path takes precedence over coordinates.

[scripts/sample_use.py#L116-L134](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/scripts/sample_use.py#L116-L134) · [configs/sample/examples/sbdd.yml#L9-L22](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/configs/sample/examples/sbdd.yml#L9-L22)

**Model weights** · File listed

The Zenodo release lists model_weights.tar.gz separately from data_test.tar.gz. The archive listing does not identify which internal file was loaded for a particular example.

[Zenodo 17801271 · model and data archives](https://zenodo.org/records/17801271) · [README.md#L46-L54](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/README.md#L46-L54)

**Dataset split** · Code inspected

The SBDD test YAML loads test/assemblies/lmdb/sbdd_csd.lmdb and the csd database. A generic split script does not establish the exact contents of this assembly.

[configs/sample/test/sbdd_csd/base.yml#L47-L56](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/configs/sample/test/sbdd_csd/base.yml#L47-L56) · [scripts/split_pl_dataset.py#L11-L19](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/scripts/split_pl_dataset.py#L11-L19)

**Evaluation protocol** · Code inspected

evaluate_sbdd.py keeps the first score from each of score_only, minimize and dock. This is the SBDD evaluator, separate from the pose prediction task.

[evaluate/evaluate_sbdd.py#L60-L82](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/evaluate/evaluate_sbdd.py#L60-L82)


## pocketxmol-ref

**[PocketXMol · Ligand-defined pocket](https://qianrong0709.github.io/PocketLens/#/methods/pocketxmol?config=pocketxmol-ref)** · [Original paper](https://doi.org/10.1016/j.cell.2026.01.003) · Checked 2026-12-23

**Inference entry** · Code inspected

sample_use.py prioritizes ref_ligand_path for site extraction. It can also fall back to an input ligand when neither a reference nor a center was supplied.

[scripts/sample_use.py#L116-L134](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/scripts/sample_use.py#L116-L134)

**Model weights** · File listed

The Zenodo release lists model_weights.tar.gz separately from data_test.tar.gz. The archive listing does not identify which internal file was loaded for a particular example.

[Zenodo 17801271 · model and data archives](https://zenodo.org/records/17801271) · [README.md#L46-L54](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/README.md#L46-L54)

**Dataset split** · Code inspected

The SBDD test YAML loads test/assemblies/lmdb/sbdd_csd.lmdb and the csd database. A generic split script does not establish the exact contents of this assembly.

[configs/sample/test/sbdd_csd/base.yml#L47-L56](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/configs/sample/test/sbdd_csd/base.yml#L47-L56) · [scripts/split_pl_dataset.py#L11-L19](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/scripts/split_pl_dataset.py#L11-L19)

**Evaluation protocol** · Code inspected

evaluate_sbdd.py keeps the first score from each of score_only, minimize and dock. This is the SBDD evaluator, separate from the pose prediction task.

[evaluate/evaluate_sbdd.py#L60-L82](https://github.com/pengxingang/PocketXMol/blob/65488cf635c856101dbe703ac97e2f10f58e005c/evaluate/evaluate_sbdd.py#L60-L82)


## resgen-denovo

**[ResGen · De novo / multiscale](https://qianrong0709.github.io/PocketLens/#/methods/resgen?config=resgen-denovo)** · [Original paper](https://www.nature.com/articles/s42256-023-00712-7) · Checked 2026-12-23

**Inference entry** · Code inspected

gen.py reads a receptor and the SDF coordinates to locate the pocket, then masks ligand atoms. A center override runs after the default SDF branch.

[gen.py#L158-L178](https://github.com/OdinZhang/ResGen/blob/2db3defa69c8cd45f6e85966ca75b1e4b6cd5a3e/gen.py#L158-L178) · [gen.py#L104-L121](https://github.com/OdinZhang/ResGen/blob/2db3defa69c8cd45f6e85966ca75b1e4b6cd5a3e/gen.py#L104-L121)

**Model weights** · File listed

The linked val_172.pt matches gen.py. The separate sample YAML names a different training checkpoint.

[val_172.pt](https://drive.google.com/file/d/1RoVnHBLuPGFh2qGlCMoCRKtY-Rribp0j/view) · [gen.py#L104-L109](https://github.com/OdinZhang/ResGen/blob/2db3defa69c8cd45f6e85966ca75b1e4b6cd5a3e/gen.py#L104-L109) · [configs/sample.yml#L5-L10](https://github.com/OdinZhang/ResGen/blob/2db3defa69c8cd45f6e85966ca75b1e4b6cd5a3e/configs/sample.yml#L5-L10)

**Dataset split** · Code inspected

The sampling and training YAML files specify split_by_name.pt. gen.py accepts a custom complex without enforcing membership.

[configs/sample.yml#L1-L9](https://github.com/OdinZhang/ResGen/blob/2db3defa69c8cd45f6e85966ca75b1e4b6cd5a3e/configs/sample.yml#L1-L9) · [configs/train_res.yml#L72-L75](https://github.com/OdinZhang/ResGen/blob/2db3defa69c8cd45f6e85966ca75b1e4b6cd5a3e/configs/train_res.yml#L72-L75) · [data/split_by_name.pt](https://github.com/OdinZhang/ResGen/blob/2db3defa69c8cd45f6e85966ca75b1e4b6cd5a3e/data/split_by_name.pt)

**Evaluation protocol** · Code inspected

The batch evaluator calls docking_with_sdf and parses docked poses. The qvina02 search is distinct from the separate score-only helper. Paths are machine-specific.

[evaluation/docking_evaluation.py#L23-L47](https://github.com/OdinZhang/ResGen/blob/2db3defa69c8cd45f6e85966ca75b1e4b6cd5a3e/evaluation/docking_evaluation.py#L23-L47) · [evaluation/docking_utils.py#L134-L166](https://github.com/OdinZhang/ResGen/blob/2db3defa69c8cd45f6e85966ca75b1e4b6cd5a3e/evaluation/docking_utils.py#L134-L166)


## sculptdrug-denovo

**[SculptDrug · De novo / spatial boundaries](https://qianrong0709.github.io/PocketLens/#/methods/sculptdrug?config=sculptdrug-denovo)** · [Original paper](https://ojs.aaai.org/index.php/AAAI/article/download/37139/41101) · Checked 2026-12-24

**Inference entry** · Unverified

The authors describe the implementation as being reorganized. The inspected tree exposes results and a log. A runnable sampler was not present.

[README.md#L12-L16](https://github.com/decisionintelligence/SculptDrug/blob/6182c116c4a7119968a47b23ccc374e5e9f3b43c/README.md#L12-L16) · [Inspected repository tree](https://github.com/decisionintelligence/SculptDrug/tree/6182c116c4a7119968a47b23ccc374e5e9f3b43c)

**Model weights** · Unverified

outputs/generated.pt is labelled as generated results. No corresponding model checkpoint was identified.

[README.md#L12-L16](https://github.com/decisionintelligence/SculptDrug/blob/6182c116c4a7119968a47b23ccc374e5e9f3b43c/README.md#L12-L16) · [outputs/generated.pt](https://github.com/decisionintelligence/SculptDrug/blob/6182c116c4a7119968a47b23ccc374e5e9f3b43c/outputs/generated.pt)

**Dataset split** · Paper reports

The preprint reports a CrossDocked training set of 100,000 complexes and 100 test complexes. An exact partition manifest was not verified.

[Preprint · experimental setup and Table 1](https://arxiv.org/abs/2511.12489)

**Evaluation protocol** · Paper reports

The reported comparison uses 100 generated ligands per test complex and separates Vina Score, Min and Dock. Summary logs do not establish evaluator settings.

[Preprint · experimental setup and Table 1](https://arxiv.org/abs/2511.12489) · [outputs/log.txt#L20-L28](https://github.com/decisionintelligence/SculptDrug/blob/6182c116c4a7119968a47b23ccc374e5e9f3b43c/outputs/log.txt#L20-L28)


## sefmol-rl

**[SeFMol · RL-steered semi-flexible ligand](https://qianrong0709.github.io/PocketLens/#/methods/sefmol?config=sefmol-rl)** · [Original paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13082329/) · Checked 2026-12-23

**Inference entry** · Code inspected

sample.py takes the test set, property vector and sefmol_sample mode. The parser accepts start_id and end_id, while the README uses start_index and end_index.

[sample.py#L117-L130](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/sample.py#L117-L130) · [sample.py#L165-L179](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/sample.py#L165-L179) · [README.md#L118-L125](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/README.md#L118-L125)

**Model weights** · File listed

Zenodo lists checkpoint.tar.gz separately from eval_results.tar.gz. The sampler defaults to ./ckpt.pt. The mapping inside the archive was not tested.

[Zenodo 17790890 · release files](https://zenodo.org/records/17790890) · [sample.py#L125-L128](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/sample.py#L125-L128) · [README.md#L88-L99](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/README.md#L88-L99)

**Dataset split** · Code inspected

RL and sampling YAMLs select crossdocked_pocket10_pose_split.pt. The default inclusive range is 0 to 99. The pretraining Molecule3D split is separate.

[configs/rl.yml#L1-L6](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/configs/rl.yml#L1-L6) · [configs/sampling.yml#L11-L15](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/configs/sampling.yml#L11-L15) · [configs/training.yml#L1-L13](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/configs/training.yml#L1-L13) · [sample.py#L117-L121](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/sample.py#L117-L121)

**Evaluation protocol** · Code inspected

vina_score runs both score_only and minimize. vina_dock adds a docking search. The default is vina_score. The result aggregator reads each mode separately.

[eval_split_diff.py#L44-L48](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/eval_split_diff.py#L44-L48) · [eval_split_diff.py#L116-L134](https://github.com/sii-pilab/SeFMol/blob/39349e2c5904a5e4ec41aa01e495fa8b824726b2/eval_split_diff.py#L116-L134)


## surfgen-mesh

**[SurfGen · Prepared pocket surface](https://qianrong0709.github.io/PocketLens/#/methods/surfgen?config=surfgen-mesh)** · [Original paper](https://doi.org/10.1038/s43588-023-00530-2) · Checked 2026-12-23

**Inference entry** · Code inspected

gen.py converts a PLY surface to pocket data. The surface-generation example is a separate upstream operation.

[gen.py#L48-L65](https://github.com/OdinZhang/SurfGen/blob/9b216de20cf82fa6ea5b3c84786770d19a6e273c/gen.py#L48-L65) · [README.md#L101-L106](https://github.com/OdinZhang/SurfGen/blob/9b216de20cf82fa6ea5b3c84786770d19a6e273c/README.md#L101-L106)

**Model weights** · File listed

The author link lists surfgen.pt and gen.py expects that name under ckpt/.

[surfgen.pt](https://drive.google.com/file/d/1SHSzwK_DOh1ClWFP7jCgMNE43b1MWV2e/view) · [gen.py#L48-L55](https://github.com/OdinZhang/SurfGen/blob/9b216de20cf82fa6ea5b3c84786770d19a6e273c/gen.py#L48-L55) · [README.md#L137-L143](https://github.com/OdinZhang/SurfGen/blob/9b216de20cf82fa6ea5b3c84786770d19a6e273c/README.md#L137-L143)

**Dataset split** · Code inspected

Training and sample YAMLs name split_by_name.pt. The README labels the linked split differently. Confirm the local filename before using it.

[configs/train.yml#L72-L75](https://github.com/OdinZhang/SurfGen/blob/9b216de20cf82fa6ea5b3c84786770d19a6e273c/configs/train.yml#L72-L75) · [configs/sample.yml#L1-L7](https://github.com/OdinZhang/SurfGen/blob/9b216de20cf82fa6ea5b3c84786770d19a6e273c/configs/sample.yml#L1-L7) · [README.md#L65-L69](https://github.com/OdinZhang/SurfGen/blob/9b216de20cf82fa6ea5b3c84786770d19a6e273c/README.md#L65-L69)

**Evaluation protocol** · Code inspected

The docking_with_sdf helper invokes qvina02 with a 20 Å cube. This documents the search helper independently of any score-only path.

[evaluation/docking_utils.py#L134-L164](https://github.com/OdinZhang/SurfGen/blob/9b216de20cf82fa6ea5b3c84786770d19a6e273c/evaluation/docking_utils.py#L134-L164)


## tagmol-guided

**[TAGMol · Multiple objective guidance](https://qianrong0709.github.io/PocketLens/#/methods/tagmol?config=tagmol-guided)** · [Original paper](https://arxiv.org/abs/2406.01650) · Checked 2026-12-24

**Inference entry** · Code inspected

scripts/sample_multi_guided_diffusion.py selects a test example and loads a diffusion backbone plus objective-specific guide checkpoints. The example combines QED, SA and binding affinity.

[scripts/sample_multi_guided_diffusion.py#L173-L217](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/scripts/sample_multi_guided_diffusion.py#L173-L217) · [configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml#L1-L30](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml#L1-L30) · [README.md#L90-L98](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/README.md#L90-L98) · [configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml)

**Model weights** · Author documentation

The authors link one folder for the backbone and guide models. The YAML specifies distinct checkpoints. The hosted file list could not be independently confirmed. A user reported a broken link. That report does not establish permanent removal.

[Issue 4 · user report](https://github.com/MoleculeAI/TAGMol/issues/4) · [README.md#L40-L42](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/README.md#L40-L42) · [configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml#L1-L24](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/configs/noise_guide_multi/sampling_guided_qed_0.33_sa_0.33_ba_0.34.yml#L1-L24)

**Dataset split** · Code inspected

CrossDocked v1.1 uses crossdocked_pocket10_pose_split.pt. The documented multi-guide batch covers test indices 0–99.

[configs/training.yml#L1-L5](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/configs/training.yml#L1-L5) · [README.md#L90-L98](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/README.md#L90-L98) · [Experimental setup and evaluation](https://arxiv.org/abs/2406.01650)

**Evaluation protocol** · Code inspected

The README explicitly selects vina_score, producing raw and locally minimized results. Redocking requires vina_dock. The script does not set a default for the mode. The evaluator sets exhaustiveness to 16 by default.

[scripts/evaluate_diffusion.py#L108-L125](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/scripts/evaluate_diffusion.py#L108-L125) · [scripts/evaluate_diffusion.py#L44-L46](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/scripts/evaluate_diffusion.py#L44-L46) · [README.md#L127-L132](https://github.com/MoleculeAI/TAGMol/blob/58cf0d75d829b711444bc5e7eb90a50073c43762/README.md#L127-L132)


## targetdiff-pocket

**[TargetDiff · Prepared pocket with supplied sampling.yml](https://qianrong0709.github.io/PocketLens/#/methods/targetdiff?config=targetdiff-pocket)** · [Original paper](https://openreview.net/forum?id=kJqXEPXMsE0) · Checked 2026-12-24

**Inference entry** · Code inspected

sample_for_pocket.py takes the supplied pocket PDB as protein atoms and loads the configured model. The sample YAML chooses the atom-count prior.

[scripts/sample_for_pocket.py#L18-L40](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/scripts/sample_for_pocket.py#L18-L40) · [scripts/sample_for_pocket.py#L51-L70](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/scripts/sample_for_pocket.py#L51-L70) · [configs/sampling.yml#L1-L10](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/configs/sampling.yml#L1-L10)

**Model weights** · Author documentation

The original sample configuration expects pretrained_diffusion.pt. The authors’ folder inventory remains unconfirmed. CBGBench lists a separate pretrained.pt under denovo/targetdiff. Its compatibility with the original pocket wrapper is unknown.

[CBGBench README.MD#L241-L262](https://github.com/EDAPINENUT/CBGBench/blob/983fca2a066e1ba9c9f06b2a61ef207ff3c86264/README.MD#L241-L262) · [CBGBench · denovo/targetdiff/pretrained.pt (separate implementation)](https://drive.google.com/drive/folders/1M2BX3RXVcnqUQTmyFJSKYDivv6IssIAH) · [README.md#L86-L92](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/README.md#L86-L92) · [configs/sampling.yml#L1-L3](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/configs/sampling.yml#L1-L3)

**Dataset split** · Code inspected

The preprocessing script uses split_by_name.pt as the fixed split and writes the pose split selected by training. Custom pockets are not checked against the test partition.

[scripts/data_preparation/split_pl_dataset.py#L39-L60](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/scripts/data_preparation/split_pl_dataset.py#L39-L60) · [configs/training.yml#L1-L5](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/configs/training.yml#L1-L5)

**Evaluation protocol** · Code inspected

vina_score runs both score_only and minimize. vina_dock adds a docking search. Exhaustiveness defaults to 16. QVina is a separate branch.

[scripts/evaluate_diffusion.py#L42-L46](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/scripts/evaluate_diffusion.py#L42-L46) · [scripts/evaluate_diffusion.py#L107-L124](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/scripts/evaluate_diffusion.py#L107-L124)


## topmt-mapping

**[TopMT-GAN · Pocket mapping](https://qianrong0709.github.io/PocketLens/#/methods/topmt?config=topmt-mapping)** · [Original paper](https://doi.org/10.1039/D4SC05211K) · Checked 2026-12-24

**Inference entry** · Code inspected

The pocket branch requires a probe PDB. Without the optional original ligand, minimum and maximum atom counts and a rotatable-bond setting are required. The example supplies a ligand.

[scripts/sample_tops.py#L100-L109](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/scripts/sample_tops.py#L100-L109) · [examples/7d3i/01_sample_tops_pd.sh#L3-L9](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/examples/7d3i/01_sample_tops_pd.sh#L3-L9) · [README.md#L56-L64](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/README.md#L56-L64)

**Model weights** · File listed

The repository lists separate topology and atom-type assignment checkpoints. Both stages are referenced in the example scripts.

[saved_models/top_sample/checkpoints/epoch=4-step=366300.ckpt](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/saved_models/top_sample/checkpoints/epoch%3D4-step%3D366300.ckpt) · [saved_models/type_assign/checkpoints/epoch=2280-step=510900.ckpt](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/saved_models/type_assign/checkpoints/epoch%3D2280-step%3D510900.ckpt) · [examples/7d3i/01_sample_tops_pd.sh#L3-L8](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/examples/7d3i/01_sample_tops_pd.sh#L3-L8) · [examples/7d3i/02_assign_mols.sh#L3-L7](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/examples/7d3i/02_assign_mols.sh#L3-L7)

**Dataset split** · Partial evidence

The paper describes a filtered PubChem subset for topology and 15,000 Enamine fragments for assignment. Exact partition membership by generation mode was not confirmed. The DGT loader shuffles a single collection of batch files. This establishes data ingestion only. A mode-specific partition for topology and assignment is still needed.

[scripts/train_DGT.py#L54-L57](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/scripts/train_DGT.py#L54-L57) · [src/pbdd/data_processing/dataset.py#L45-L51](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/src/pbdd/data_processing/dataset.py#L45-L51) · [Methods · Dataset](https://doi.org/10.1039/D4SC05211K)

**Evaluation protocol** · Code inspected

Assignment calls a Vina optimization helper. The post-docking stage performs a separate search and requests one pose. Keep those scores separate.

[scripts/assign_from_tops.py#L271-L276](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/scripts/assign_from_tops.py#L271-L276) · [src/pbdd/post_processing/scoring.py#L27-L48](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/src/pbdd/post_processing/scoring.py#L27-L48) · [src/pbdd/post_processing/scoring.py#L55-L72](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/src/pbdd/post_processing/scoring.py#L55-L72) · [scripts/post_docking.py#L147-L166](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/scripts/post_docking.py#L147-L166)


## topmt-scaffold

**[TopMT-GAN · Scaffold hopping](https://qianrong0709.github.io/PocketLens/#/methods/topmt?config=topmt-scaffold)** · [Original paper](https://doi.org/10.1039/D4SC05211K) · Checked 2026-12-24

**Inference entry** · Code inspected

sample_tops.py selects the original ligand as the shape in scaffold_hopping mode. Receptor-based scoring is downstream.

[scripts/sample_tops.py#L99-L109](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/scripts/sample_tops.py#L99-L109) · [README.md#L56-L64](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/README.md#L56-L64)

**Model weights** · File listed

The repository lists separate topology and atom-type assignment checkpoints. Both stages are referenced in the example scripts.

[saved_models/top_sample/checkpoints/epoch=4-step=366300.ckpt](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/saved_models/top_sample/checkpoints/epoch%3D4-step%3D366300.ckpt) · [saved_models/type_assign/checkpoints/epoch=2280-step=510900.ckpt](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/saved_models/type_assign/checkpoints/epoch%3D2280-step%3D510900.ckpt) · [examples/7d3i/01_sample_tops_pd.sh#L3-L8](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/examples/7d3i/01_sample_tops_pd.sh#L3-L8) · [examples/7d3i/02_assign_mols.sh#L3-L7](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/examples/7d3i/02_assign_mols.sh#L3-L7)

**Dataset split** · Partial evidence

The paper describes a filtered PubChem subset for topology and 15,000 Enamine fragments for assignment. Exact partition membership by generation mode was not confirmed. The DGT loader shuffles a single collection of batch files. This establishes data ingestion only. A mode-specific partition for topology and assignment is still needed.

[scripts/train_DGT.py#L54-L57](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/scripts/train_DGT.py#L54-L57) · [src/pbdd/data_processing/dataset.py#L45-L51](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/src/pbdd/data_processing/dataset.py#L45-L51) · [Methods · Dataset](https://doi.org/10.1039/D4SC05211K)

**Evaluation protocol** · Code inspected

Assignment calls a Vina optimization helper. The post-docking stage performs a separate search and requests one pose. Keep those scores separate.

[scripts/assign_from_tops.py#L271-L276](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/scripts/assign_from_tops.py#L271-L276) · [src/pbdd/post_processing/scoring.py#L27-L48](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/src/pbdd/post_processing/scoring.py#L27-L48) · [src/pbdd/post_processing/scoring.py#L55-L72](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/src/pbdd/post_processing/scoring.py#L55-L72) · [scripts/post_docking.py#L147-L166](https://github.com/aeghnnsw/TopMT/blob/864bc43b86ac3d8ba5aa95c5ce7990bb62f49b78/scripts/post_docking.py#L147-L166)


## voxbind-denovo

**[VoxBind · De novo / walk-jump](https://qianrong0709.github.io/PocketLens/#/methods/voxbind?config=voxbind-denovo)** · [Original paper](https://proceedings.mlr.press/v235/pinheiro24a.html) · Checked 2026-12-24

**Inference entry** · Code inspected

sample_from_file.py passes the PDB and ligand SDF through preprocessing. The default chain_init=denovo does not initialize the chain with ligand density. The reference file is still read.

[voxbind/sample_from_file.py#L17-L38](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/sample_from_file.py#L17-L38) · [voxbind/utils/sampling_utils.py#L282-L306](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/utils/sampling_utils.py#L282-L306) · [README.md#L61-L85](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/README.md#L61-L85) · [voxbind/configs/wjs/sampling.yaml#L1-L5](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/configs/wjs/sampling.yaml#L1-L5)

**Model weights** · Unverified

In issue 1 a maintainer said release authorization had not been granted at the time. No later official checkpoint listing was confirmed in this review.

[VoxBind issue 1 · maintainer response](https://github.com/Genentech/Voxbind/issues/1#issuecomment-2271131433) · [README.md#L40-L58](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/README.md#L40-L58)

**Dataset split** · Code inspected

Preprocessing reads split_by_name.pt. The loader reserves 100 shuffled training examples for validation with seed 1234. The test file is separate. The README example overrides the YAML to validation.

[voxbind/dataset/preprocess_crossdocked.py#L104-L110](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/dataset/preprocess_crossdocked.py#L104-L110) · [voxbind/dataset/crossdocked.py#L53-L60](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/dataset/crossdocked.py#L53-L60) · [voxbind/configs/wjs/sampling.yaml#L1-L11](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/configs/wjs/sampling.yaml#L1-L11) · [README.md#L52-L58](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/README.md#L52-L58)

**Evaluation protocol** · Paper reports

The CrossDocked test table separates the generated pose, local minimization and redocking. The 8UWP file example is outside that table. The file wrapper counts distinct SMILES after conversion. This is an output stopping rule. It does not implement benchmark scoring.

[voxbind/utils/sampling_utils.py#L294-L324](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/utils/sampling_utils.py#L294-L324) · [Table 1 and Vina metric definitions](https://proceedings.mlr.press/v235/pinheiro24a.html) · [README.md#L61-L68](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/README.md#L61-L68)


## voxbind-seed

**[VoxBind · Ligand-initialized Langevin chain](https://qianrong0709.github.io/PocketLens/#/methods/voxbind?config=voxbind-seed)** · [Original paper](https://proceedings.mlr.press/v235/pinheiro24a.html) · Checked 2026-12-24

**Inference entry** · Code inspected

sample_from_file.py passes the PDB and ligand SDF through preprocessing. The 6AU3 example sets chain_init=ligand and warmup=0.

[voxbind/sample_from_file.py#L17-L38](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/sample_from_file.py#L17-L38) · [voxbind/utils/sampling_utils.py#L282-L306](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/utils/sampling_utils.py#L282-L306) · [README.md#L61-L85](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/README.md#L61-L85) · [voxbind/configs/wjs/sampling.yaml#L1-L5](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/configs/wjs/sampling.yaml#L1-L5)

**Model weights** · Unverified

In issue 1 a maintainer said release authorization had not been granted at the time. No later official checkpoint listing was confirmed in this review.

[VoxBind issue 1 · maintainer response](https://github.com/Genentech/Voxbind/issues/1#issuecomment-2271131433) · [README.md#L40-L58](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/README.md#L40-L58)

**Dataset split** · Code inspected

Preprocessing reads split_by_name.pt. The loader reserves 100 shuffled training examples for validation with seed 1234. The test file is separate. The README example overrides the YAML to validation.

[voxbind/dataset/preprocess_crossdocked.py#L104-L110](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/dataset/preprocess_crossdocked.py#L104-L110) · [voxbind/dataset/crossdocked.py#L53-L60](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/dataset/crossdocked.py#L53-L60) · [voxbind/configs/wjs/sampling.yaml#L1-L11](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/configs/wjs/sampling.yaml#L1-L11) · [README.md#L52-L58](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/README.md#L52-L58)

**Evaluation protocol** · Partial evidence

The 6AU3 ligand-initialized example specifies 100 steps and no warm-up. No separate benchmark scoring protocol was established for this example. The file wrapper counts distinct SMILES after conversion. This is an output stopping rule. It does not implement benchmark scoring.

[voxbind/utils/sampling_utils.py#L294-L324](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/voxbind/utils/sampling_utils.py#L294-L324) · [README.md#L74-L85](https://github.com/Genentech/Voxbind/blob/863a94a05db526a5c7896eb8dbb204540c6480e7/README.md#L74-L85)


## wang-ed-experimental

**[Wang et al. (2022) · Experimental pocket density](https://qianrong0709.github.io/PocketLens/#/methods/wang-ed?config=wang-ed-experimental)** · [Original paper](https://doi.org/10.1038/s41598-022-19363-6) · Checked 2026-12-24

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


## yueldesign-joint

**[YuelDesign · Joint protein–ligand diffusion](https://qianrong0709.github.io/PocketLens/#/methods/yueldesign?config=yueldesign-joint)** · [Original paper](https://doi.org/10.1126/sciadv.aeb7045) · Checked 2026-12-24

**Inference entry** · Code inspected

yuel_design.py reads a pocket PDB, accepts an optional ligand_size and passes the pocket structure to the design routine. This wrapper alone does not resolve the movable-atom mask.

[yuel_design.py#L19-L36](https://github.com/hust220/yuel_design/blob/f2893c29b15989e55366887abec5f9ab1d78b4ad/yuel_design.py#L19-L36) · [yuel_design.py#L321-L325](https://github.com/hust220/yuel_design/blob/f2893c29b15989e55366887abec5f9ab1d78b4ad/yuel_design.py#L321-L325) · [yuel_design.py#L359-L368](https://github.com/hust220/yuel_design/blob/f2893c29b15989e55366887abec5f9ab1d78b4ad/yuel_design.py#L359-L368)

**Model weights** · File listed

Zenodo lists moad.ckpt. The README maps this file to the local checkpoints directory.

[Zenodo 17702010 · moad.ckpt](https://zenodo.org/records/17702010) · [README.md#L41-L56](https://github.com/hust220/yuel_design/blob/f2893c29b15989e55366887abec5f9ab1d78b4ad/README.md#L41-L56)

**Dataset split** · Code inspected

The similarity-constrained MOAD splitter groups examples before allocation with an 80% training target. The random fallback reserves 50 validation cases. The released weights do not identify a unique split here.

[data/MOAD/similarity_constrained_split.py#L184-L206](https://github.com/hust220/yuel_design/blob/f2893c29b15989e55366887abec5f9ab1d78b4ad/data/MOAD/similarity_constrained_split.py#L184-L206) · [data/MOAD/split_moad.py#L3-L12](https://github.com/hust220/yuel_design/blob/f2893c29b15989e55366887abec5f9ab1d78b4ad/data/MOAD/split_moad.py#L3-L12) · [README.md#L151-L175](https://github.com/hust220/yuel_design/blob/f2893c29b15989e55366887abec5f9ab1d78b4ad/README.md#L151-L175)

**Evaluation protocol** · Code inspected

The wrapper checks connectivity, ring sizes and kekulization. Its batch summary counts valid outputs per request after up to ten outer attempts, so it cannot measure single-attempt validity. The paper’s pocket similarity, Vina and MedusaDock comparisons were not verified in this wrapper.

[yuel_design.py#L157-L181](https://github.com/hust220/yuel_design/blob/f2893c29b15989e55366887abec5f9ab1d78b4ad/yuel_design.py#L157-L181) · [yuel_design.py#L355-L388](https://github.com/hust220/yuel_design/blob/f2893c29b15989e55366887abec5f9ab1d78b4ad/yuel_design.py#L355-L388) · [Results · Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13060587/)
