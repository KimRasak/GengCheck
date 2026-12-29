# GengCheck｜耿同学查论文

**论文说提升了，数字对得上吗？**

GengCheck 是一个开源论文核查工具箱。灵感来自「耿同学」的学术打假思路，独立开发，非本人或团队官方项目。我们公开复算方法，不用异常分数给作者定性。

*Reproducible checks for research tables, metric consistency and experimental figures.*

## 腾讯署名论文：优先复核与证据

**已抽查 26 篇，其中 11 篇明确署名混元。** [首批 5 篇](checks/README.md) · [第二批 20 篇](checks/tencent/README.md) · 上述预印本 1 篇。只核对指定表格或陈述，非全量调查。[仅核对署名的候选](checks/tencent/pending.md)不计入。

### POET（腾讯混元，EMNLP 2026）｜公开评测代码与数据

[论文原文](https://aclanthology.org/2026.emnlp-main.1534.pdf) · [代码行号、数据版本与复现步骤](checks/tencent/poet/README.md) · [独立核查脚本](checks/tencent/poet/audit.py)

| 核查项 | 首页登记结果 |
| --- | --- |
| **调用失败仍得满分** | 在合成测试中，模拟模型调用连续失败 10 次。批量评测脚本把原始顺序当作预测，恰好等于标准答案，Accuracy 和 Spearman 均为 **1.0**。 |
| **默认评测包含训练组** | 默认输入共 9,468 组，按组 ID 和标准顺序全文比对，包含公开训练集 **7,560/7,560** 组和测试集 **990/990** 组。两个公开划分本身没有整组重叠。 |
| **数据规模不符** | 论文写训练 8,468 组、测试 1,000 组，测试每组 5 首。公开文件分别为 7,560 和 990 组，其中 18 个测试组只有 4 首。 |
| **准确率定义不同** | 论文要求整组全对，代码按单首位置计分。五首中只交换前两首，按论文得 **0%**，按代码得 **60%**。若 1,000 组各计一次，表 2、11–13 中 16 个准确率有 12 个不可能是整组全对比例，例如 81.64% 对应 816.4 组。 |
| **相同诗文、不同标准名次** | 公开测试集 15 组、训练集 25 组存在组内重复诗文。测试组 `11-1` 的候选 3 和 5 全文相同，标准名次却为第 2 和第 4。 |

以上核查针对公开版本。未取得论文实际运行参数和逐组日志，无法确认实验是否使用默认输入、触发失败回退，或因此改变了报告成绩。

### Stream3D-VLM（腾讯混元）｜已知评测污染

[原文与证据链](checks/tencent/stream3d.md) · 2026-12-28，[仓库所有者确认](https://github.com/hanxunyu/Stream3D-VLM/issues/11#issuecomment-8142784466)发布的 4B 模型训练时混入 Forward 测试数据，并宣布决定从 ECCV 撤稿。该子集不再是独立测试。作者称系误混，现有证据不能证明故意造假。

### 其他数字差异与待核项

先列可复算的差异，再列依赖统计口径的疑点。可复算项按是否改变比较方向、是否涉及作者方法排序，不推断主观意图。

| 优先复核 | 原文与证据 | 对比较结果的影响 |
| --- | --- | --- |
| 1 · [长文本翻译](https://aclanthology.org/2024.findings-acl.428.pdf#page=6)（Findings ACL 2024） | [表 3 十项均值](checks/2024.findings-acl.428.csv)：GPT-3.5 **30.48**、腾讯翻译 **30.29**。§4.2 正文恰好对调。 | 两者领先方向反转，差距仍为 0.19 d-BLEU；可能是抄录错误。 |
| 2 · [CogDual](https://aclanthology.org/2025.emnlp-main.1389.pdf#page=15)（EMNLP 2025，混元） | [表 6，12 行中 1 行超差](checks/tencent/2025.emnlp-main.1389.csv)：Qwen2.5-7B + CogDual-RL 报 **41.94**，四项等权均值 **41.69**。 | 比同组 SFT 领先 1.26 而非 1.51，排名不变。 |
| 3 · [ScaleQuest](https://aclanthology.org/2025.acl-long.658.pdf#page=5)（ACL 2025） | [表 1，23 个完整行中 1 行超差](checks/tencent/2025.acl-long.658.csv)：DeepSeekMath-7B-RL 报 **49.3**，四项等权均值 **50.25**。 | 相差 0.95，涉及教师模型行，非作者方法得分。 |

#### 待确认统计口径 · [计算与适用条件](checks/tencent/README.md)

| 论文 | 疑点 | 还需确认 |
| --- | --- | --- |
| [POET 表 5](https://aclanthology.org/2026.emnlp-main.1534.pdf#page=8) | 生成榜 12 个模型平均名次之和为 **77.58**，完整排名应为 **78**。 | 是否缺评、如何处理并列、各模型分母是否一致。此项与上面的 Poetry-Tree 评测不同。 |
| [MMSafeAware 表 3](https://aclanthology.org/2025.acl-long.832.pdf#page=6) | GPT-4V 的准确率 41.1% 与引言中的误判率 59.9% 合计 **101%**。 | 两者是否按相同样本、相同分母计算。 |
| [SAGE 表 1](https://aclanthology.org/2026.findings-acl.1905.pdf#page=6) | 摘要一致率 **85.3%**，表中平均一致率 82.65%，与多数意见一致率 95.00%。 | 摘要数字采用哪种汇总方法。 |

## 工具能查什么

| 要核查的问题 | 现在能做什么 | 输入 |
| --- | --- | --- |
| 表格里的平均分算对了吗？ | 按等权均值复算，列出超过容差的行 | [分项与报告值](examples/means.csv) |
| 两个指标能同时成立吗？ | 检查当前占比是否超过历史累计占比、累计占比是否下降 | [按时间排列的比例](examples/metrics.csv) |
| 不同实验的曲线是否共享波动？ | 提取 PDF 矢量路径，匹配二阶差分、拟合缩放和平移，并初筛常见随机序列 | PDF |

## 先试两份合成数据

表格和指标模块只需 Python 3.10+ 标准库。先按示例整理 CSV，工具不会自动猜测论文中的列含义。

```sh
python3 gengcheck.py means examples/means.csv
python3 gengcheck.py metrics examples/metrics.csv
```

第一条命令会指出第二行报告的 `81.77` 与复算均值 `80.7667…` 不一致。第二条会指出第 2 轮当前占比超过累计占比、第 3 轮累计占比下降。结果以 JSON 输出，可用 `--tol` 设置绝对容差。

- **均值**：默认容差 `0.01`，适用于分项和平均分都保留两位小数的常见情况。加权平均、不同样本量或只汇总部分列时，先确认口径。
- **指标**：每个 CSV 只放一组按时间排序的实验。比例范围 `[0,1]`，默认容差 `0.001`。要求总体固定、时点对齐、累计包含当前；滚动窗口不适用。
- **复核**：先回看图注、单位、原始数据和勘误。命中只说明需要解释，不是学术不端结论。请勿在公开 Issue 中上传未公开论文或未经核实的指控。

## 后续方向（尚未实现）

- 跨论文核对基线分数，标明数据集版本与评测协议差异。
- 复算正文中的提升幅度，检查是否改变方法排名。
- 检查引用来源是否支持文中的具体陈述。

## 实验曲线检测 · PDF curve screening

An exploratory screen for shared shapes in research figures, not a test for fabrication. Work in a separate, private data directory. Use trusted or sandboxed inputs. Review the proceedings host's terms before batch access. The curve pilot reports aggregate counts only.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m unittest -v
repo=$PWD
mkdir -p ../local-data && cd ../local-data
curl -fsSL https://proceedings.mlr.press/v267/ -o index
python "$repo/collect.py" 10  # small pilot; accepts a target count
python "$repo/extract.py"
python "$repo/match.py"
```

Alternatively skip collection and put local PDFs in an empty data directory. Requires curl for collection. Use a fresh directory for every corpus; extraction caches JSON by stem. Check successful file counts before interpreting coverage. Selection uses title terms and stable priority order in collect.py, not random sampling.

- Extraction: stroked contiguous line paths, monotone x, at least 20 vertices. Raster figures, many curves encoded as Beziers and short series are missed. Multiple paths may represent one series. Vertices are not necessarily measurements.
- `pairs.tsv` (no header): file stem, zero-based path index, one-based page for each path, vertex count, signed cosine of second differences, slope and max absolute error in PDF points for the affine y fit (first to second). Grouped by vertex count; absolute cosine above 0.995. This does not align the x axes. Smooth curves, shared controls, redraws and clipping can generate large numbers of false matches. Pair enumeration is quadratic per length.
- `noise.tsv`: stem, path index, page, absolute cosine, seed, generator, distribution, offset. Compares the first 40 vertices to a small fixed NumPy reference bank (20 seeds, 2 generators, 2 distributions, offsets 0–500). Threshold 0.90. No multiple-testing calibration. Never interpret a hit without an independent full-series fit and controls.
- For follow-up, independently recover axis ticks and units, check captions and methods, compare against original data and ask authors about plausible explanations. No score infers intent.

## Pilot (ICML 2025)

On a 500-PDF title-filtered sample, 24,745 paths from 229 papers passed extraction; 22,282 survived the roughness filter, spanning 222 papers. 16,042 paths were long enough for the noise screen. No reference-bank hits. This is not evidence that the figures are correct, nor a prevalence estimate. Synthetic tests cover only basic invariants, not benchmark accuracy.
