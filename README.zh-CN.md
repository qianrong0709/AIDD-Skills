# AIDD-Skills

**手里的口袋数据能用哪些基线？之前读过的预印本，后来发表在哪了？**

[English](README.md) · [四种方法的对比示例](examples/compare.md) · [追踪一篇预印本](examples/paper.md) · [开发计划](#开发计划)

两个工具都可以独立运行。需要 Python 3.10 或更高版本，无需安装第三方 Python 包，也无需付费 API 或 Notion 账号。

| 工具 | 适合解决的问题 | 当前范围 |
| --- | --- | --- |
| [PocketLens](skills/pocketlens/SKILL.md) | 按推理时真正用到的信息选择对照方法，核对口袋定位、配体大小和蛋白质是否可动 | 59 种方法，74 个配置，每种配置附来源 |
| [AIDD-PaperTracker](skills/aidd-papertracker/SKILL.md) | 筛选新论文，核对预印本与期刊版本，追踪公开代码仓库的变化 | 22 本期刊、bioRxiv、ChemRxiv 和指定的公开 GitHub 仓库 |

## 手里有口袋文件和配体原子数，能用哪些方法？

![PocketLens 逐一检查六个配置，Apo2Mol 的预处理入口与 TargetDiff 满足已列出的输入要求](assets/demos/pocketlens.gif)

[六个配置的输入与证据](examples/compare.md) · [查看文献追踪演示](#aidd-papertracker)

在仓库根目录运行 `python3 examples/demo.py compare` 即可离线重跑。六个配置中有两个满足已列出的输入要求。比较结果前，还要核对口袋位置和配体原子数是怎么确定的。

## 先跑两个离线示例

克隆仓库后，以下两条 Python 命令可以断网运行。PocketLens 读取整理好的方法目录，PaperTracker 的演示使用虚构数据。

```sh
git clone https://github.com/qianrong0709/AIDD-Skills.git
cd AIDD-Skills
python3 skills/pocketlens/scripts/pocketlens.py MolCRAFT TargetDiff DiffSBDD Apo2Mol --markdown
python3 skills/aidd-papertracker/scripts/papers.py demo
```

## 在智能体里使用

可以把这句话发给 Codex，按需保留一个或两个目录。

> 请使用 `$skill-installer`，从 `qianrong0709/AIDD-Skills` 的 `main` 分支安装 `skills/pocketlens` 和 `skills/aidd-papertracker`。

安装后新开一个会话。其他兼容的智能体也可以按[英文说明](README.md#add-to-an-agent)分别安装。

## PocketLens

> `$pocketlens` 我手里有预先定位好的 apo 口袋和配体原子数。请比较 Apo2Mol、MolCRAFT、TargetDiff 和 DiffSBDD，逐项列出还需要什么信息，标清原文或代码依据。

```sh
pl=skills/pocketlens/scripts/pocketlens.py
python3 "$pl" --summary
python3 "$pl" --family adaptability --list
python3 "$pl" --table 4 --markdown
python3 "$pl" FLOWR OMTRA --input-scope entrypoint --markdown
python3 "$pl" --task "De novo" --available "Prepared protein pocket,Ligand atom count" --markdown
python3 "$pl" --check-text related-work.md --json
```

- `--list` 列出配置和可用的英文输入标签。`--available` 保留缺少输入的配置，方便排查缺口。同一方法的不同入口可能用到不同信息。
- 只有明确标注为 apo 的配置才会通过 `--state Apo`。建议先查看所有配置，再筛选。未知状态可以用 `--state Unknown` 单独查看。
- 把 `related-work.md` 换成本地稿件路径。工具会匹配中英文句子中的方法名，是否正确引用仍需看上下文。稿件留在本地。
- 2026 年 12 月 24 日的目录覆盖综述表 1 的 29 种三维生成方法和 2 种相关方法，另附表 4 的 8 个研究内比较案例。PGMG、ECloudGen 和正文提到的 PocketGPT 单列，均不计入 59 种方法。
- 74 个配置中，66 个已核对具体的推理代码，8 个目前仅能确认论文中的输入条件。后者即使满足已列出的全部输入，也会返回 `partial`。
- [逐项核查记录](skills/pocketlens/references/reproducibility.md)覆盖全部 74 个配置。其中 [45 个配置](https://qianrong0709.github.io/PocketLens/#/methods?entry=Code+inspected&weights=File+listed&split=Code+inspected&protocol=Code+inspected)查到了推理入口、划分选择和评估代码，也找到了权重文件或压缩包。我们没有加载权重或运行模型。用 `python3 skills/pocketlens/scripts/pocketlens.py --audit --summary` 查看各项统计。
- [38 个配置逐项复查](skills/pocketlens/references/reproducibility.md#evidence-gaps)补到 18 项直接证据。[29 个配置仍有缺口](https://qianrong0709.github.io/PocketLens/#/methods?gap=Any+gap)。可用 `--gap any --list` 查看清单。划分代码可能只负责读取分区，评估代码也可能仅覆盖有效率等指标。

[按四类浏览方法索引](skills/pocketlens/references/method-index.md) · [在线筛选和对比](https://qianrong0709.github.io/PocketLens/#/methods) · [离线数据](skills/pocketlens/references/atlas.json)

## AIDD-PaperTracker

![AIDD-PaperTracker 追踪一篇 bioRxiv 预印本，将两条 eLife DOI 与原记录关联到同一组](assets/demos/papertracker.gif)

[这篇预印本](examples/paper.md)关联了两条 eLife DOI，其中一条指向特定版本。三条记录归入同一组，阅读清单中可以只记一项。

```sh
python3 examples/demo.py trace 10.1101/2023.08.02.551720
```

两段 GIF 来自 2026 年 12 月 23 日的实际终端输出。[演示脚本](examples/demo.py)调用原有命令并精简显示 JSON 结果。回放调整了速度。文献追踪需要联网，返回的元数据可能变化。

> `$aidd-papertracker` 帮我找过去 7 天和口袋条件分子生成有关的论文。把有关联的预印本和期刊版放在一起，给出原始链接、入选理由，并标出未能核实的信息。

以下命令需要访问公开数据源。最后一条从已保存的本地快照导出 CSV。

```sh
pt=skills/aidd-papertracker/scripts
python3 "$pt/tracker.py" 10.1039/D6DD00558F
python3 "$pt/papers.py" watch --doi 10.1101/2023.08.02.551720 --follow
out=$(mktemp -d)
python3 "$pt/papers.py" discover --days 7 --topic "molecular generation" --save "$out/reading.json"
python3 "$pt/papers.py" import "$out/reading.json" --format csv > "$out/reading.csv"
```

- **发现文献**　默认按北京时间检索，使用[期刊与 48 个关键词](skills/aidd-papertracker/references/scope.json)。多次指定 `--topic` 会替换默认关键词，命中任一项即可。建议用英文关键词。可用 `--focused` 缩小范围，但有漏检风险。
- **查证版本**　题名相同也要核对作者、来源和 DOI。未查到关联时，仍需查看原文页面。一个研究可能对应多个 DOI，见[实际示例](examples/paper.md)。
- **跟踪变化**　原有的 [DOI 观察清单](skills/aidd-papertracker/references/watchlist.md)继续使用 `watchlist.py`。多来源查询使用 `papers.py watch`，首次用 `--save` 保存快照，下次用 `--previous` 读取旧快照并指定新的保存路径。两类文件需要分开。
- **核对覆盖范围**　公开查询按需访问 Crossref、bioRxiv 和 GitHub。多来源查询不完整时会保留部分结果，附带警告，返回码为 2。请先看[来源与限制](skills/aidd-papertracker/references/sources.md)，再解释空结果。
- 所有查询均按次执行。不会自动创建定时任务、发送消息或写入 Notion。原有的 [Notion 文献简报](https://github.com/qianrong0709/notion-arxiv-digest)可独立运行。

## 开发计划

| 项目 | 状态 | 工作范围 |
| --- | --- | --- |
| PocketLens | 可用 | 按推理配置对比方法、输入条件和证据 |
| AIDD-PaperTracker | 可用 | 文献筛选、版本核验、论文与代码变化追踪 |
| AIDD-Eval | 待开发 | 核对评估中的失败样本、分母与汇总方式 |
| AIDD-DataCheck | 待开发 | 检查数据集标识、训练集与测试集的配体及口袋重叠 |

## 测试与贡献

```sh
python3 -B -m unittest discover -s skills/pocketlens/tests -v
python3 -B -m unittest discover -s skills/aidd-papertracker/tests -v
```

反馈方法记录时，请注明具体配置、论文位置或固定版本的代码链接。反馈追踪问题时，请提供公开 DOI 或虚构的最小示例。请勿上传未发表稿件、密钥或私人观察清单。

PocketLens 对应综述 [*Pocket-based 3D molecular generation: binding-environment representations and pocket adaptability*](https://doi.org/10.1039/D6DD00558F)，发表于 **Digital Discovery**。引用具体方法时，请同时核对其原始论文。
