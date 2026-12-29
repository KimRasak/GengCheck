# GengCheck｜耿同学查论文

开源论文核查工具：复算表格均值、检查指标一致性、比对 PDF 实验曲线。非官方项目。

[论文复核记录](cases/README.md) · [数据索引](cases/index.csv) · [使用指南](USAGE.md) · [提交与更正](cases/TEMPLATE.md)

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

## 快速试用

```sh
python3 gengcheck.py means examples/means.csv
python3 gengcheck.py metrics examples/metrics.csv
```

## 下一批 TODO

- [ ] **腾讯 AI**：继续整理混元、腾讯 AI Lab 等团队研究人员公开发表的论文。
- [ ] **字节跳动 Seed**：整理 Seed 研究人员公开发表的论文，覆盖跨机构合作。
- [ ] **顶会**：按届抽样复核 NeurIPS、ICML、ICLR、ACL、EMNLP、CVPR 主会论文。
- [ ] **统一复核**：合并去重，按相同规则筛查，公布样本量、有效覆盖率和可复算案例。

机构归属以论文发表时的公开署名为准。选样不代表存在疑点，筛查结果不等于学术不端认定。
