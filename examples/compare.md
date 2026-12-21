# Which baselines use comparable inputs?

[Back to AIDD-Skills](../README.md) · [中文说明](../README.zh-CN.md) · [Catalog](../skills/pocketlens/references/atlas.json)

Suppose you have a localized apo pocket and a ligand atom count. The relevant unit is a **configuration**. Two entry points for the same method can use different information.

```sh
python3 skills/pocketlens/scripts/pocketlens.py Apo2Mol MolCRAFT TargetDiff DiffSBDD \
  --available "Prepared protein pocket,Ligand atom count" --markdown
```

## Read the six rows

| Method and entry point | What is missing from this inventory? | Evidence to check |
| --- | --- | --- |
| [Apo2Mol](https://pmc.ncbi.nlm.nih.gov/articles/PMC13152035/) · prepared | No listed input missing | [README §5.1](https://github.com/AIDD-LiLab/Apo2Mol). A localized apo pocket is supplied. How did you choose the atom count? |
| Apo2Mol · paired | Apo protein, holo protein and reference ligand | [README §5.2](https://github.com/AIDD-LiLab/Apo2Mol). Mapping from the bound structure provides localization information. |
| [MolCRAFT](https://arxiv.org/abs/2404.12141) · PDB | Protein structure and reference ligand | The [reference SDF helps define the pocket](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/MolCRAFT/sample_for_pocket.py#L42-L67). The [atom-count rule](https://github.com/GenSI-THUAIR/MolCRAFT/blob/743dfb5198c44ca0cec180822bd54258f9d386f1/MolCRAFT/sample_for_pocket.py#L98-L122) is a separate choice. |
| [TargetDiff](https://openreview.net/forum?id=kJqXEPXMsE0) · prepared | No listed input missing | The [entry point](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/scripts/sample_for_pocket.py#L18-L85) reads a prepared pocket. Check its origin and the [size prior](https://github.com/guanjq/targetdiff/blob/142f1eb7178480d435fe0b8cb95a99beb48997c7/configs/sampling.yml#L4-L10). |
| [DiffSBDD](https://doi.org/10.1038/s43588-024-00737-x) · conditional, residues | Protein structure and residue IDs | The [residue-list route](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/lightning_modules.py#L781-L808) requires a source for the residue selection. |
| DiffSBDD · conditional, reference | Protein structure and reference ligand | The [reference route](https://github.com/arneschneuing/DiffSBDD/blob/5d0d38d16c8932a0339fd2ce3f67ade98bbdff27/lightning_modules.py#L781-L808) uses a bound ligand to locate the pocket. |

**Two configurations match the input labels.** Only the prepared Apo2Mol entry explicitly records an apo state here. The state for the TargetDiff entry is unknown. Keep that uncertainty visible. A strict `--state Apo` filter drops it.

Before comparing published scores, document how the apo pocket was located, where the ligand atom count came from, which protein atoms could move and which structures were used for evaluation. The six entries alone do not establish a shared test split or scoring protocol.

## 中文解读

四个方法对应六种配置。按现有输入标签看，Apo2Mol 的预处理口袋入口和 TargetDiff 的口袋入口都没有缺项。前者明确记录了 apo 状态，后者只表明它接收裁好的口袋。若裁剪中心来自共晶配体，或原子数取自测试集真实配体，都需要在比较中单独说明。

用 `--json` 可以查看每个字段的证据位置和未核实项。这里核查的是公开方法的输入条件，未运行模型或复现分数。
