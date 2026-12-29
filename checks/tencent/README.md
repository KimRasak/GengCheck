# 腾讯署名论文抽查 · 2025–2026

2026-12-29 核对。共 20 篇：ACL 主会 10 篇、EMNLP 主会 3 篇、CVPR 2 篇，另列 Findings 4 篇、WMT 共享任务 1 篇。通过机构关键词和 ACL Anthology 作者索引找候选，再核对会议 PDF 首页作者单位（LATTICE 用会议补充材料首页）。链接指向核查版本，标题用简称。仅写 Tencent 的不归入混元；只引用模型、致谢或作者曾在腾讯任职均不算。含合作论文，不代表腾讯主导或作者现职。

这是非随机抽查，不是会议全量目录。每篇仅检查下列项目，未重跑实验、核查原始数据或穷尽其他版本和勘误。**差异**指按表中可见分项等权复算超出舍入容差；**待核**指需确认评价口径。其余仅表示所列检查相符。

## 明确署名混元（10 篇）

| 会议 | 原文 | 作者单位（节选） | 核查记录 |
| --- | --- | --- | --- |
| EMNLP 2025 | [CogDual](https://aclanthology.org/2025.emnlp-main.1389.pdf#page=15) | Hunyuan AI Digital Human, Tencent | **差异**：表 6，Qwen2.5-7B-Instruct + CogDual-RL 报 41.94，四项均值 41.69。见下。 |
| EMNLP 2026 | [From Poetry Parties to Poetry Critics](https://aclanthology.org/2026.emnlp-main.1534.pdf#page=8) | Tencent Hunyuan Multimodal Department | [**已复现**：无输出仍得满分、准确率口径及默认输入问题](poet/README.md)。另待核：表 5 平均名次和 77.58，若每轮均为 12 个完整名次，应为 78。见下。 |
| ACL 2026 | [Baton Voice](https://aclanthology.org/2026.acl-long.2165.pdf) | Tencent Hunyuan Multimodel Department | 表 1，情感准确率 57.6% − 48.6% = 9.0 个百分点，与正文一致。 |
| ACL 2026 | [Beyond Ranking (ATOM)](https://aclanthology.org/2026.acl-long.932.pdf) | Tencent Hunyuan | 表 2，Gemini 去掉原子分解后下降 64.31 − 58.14 = 6.17，报 6.2。 |
| ACL 2026 | [RubricBench](https://aclanthology.org/2026.acl-long.1439.pdf) | Tencent Hunyuan | [后续字段复核](../../cases/2026/acl/acl-long.1439/README.md)。表 2、3，OpenRubric + DeepSeek 的差值 84.9 − 57.8 = 27.1 个百分点。 |
| CVPR 2026 | [LATTICE（补充材料）](https://www.openaccess.thecvf.com/content/CVPR2026/supplemental/Lai_LATTICE_Democratize_High-Fidelity_CVPR_2026_supplemental.pdf) | Tencent Hunyuan | 仅核补充材料 §D.1 表 1，作者方法 F1 98.46 低于 98.53，与未超过最优重建结果的描述一致。 |
| Findings ACL 2026 | [Sentient Agent as a Judge](https://aclanthology.org/2026.findings-acl.1905.pdf#page=6) | Hunyuan AI Digital Human, Tencent | **待核**：摘要人评一致率 85.3%，§3.1 表 1 模型与人平均一致率 82.65%、与多数意见一致率 95.00%。未定位到 85.3% 的汇总公式。 |
| Findings ACL 2026 | [SSR-Zero](https://aclanthology.org/2026.findings-acl.300.pdf) | Tencent Hunyuan | 表 1，SSR-X-Zero-7B 两组六项均值 87.9967、87.1917，报 88.00、87.19。 |
| Findings EMNLP 2026 | [AFCS](https://aclanthology.org/2026.findings-emnlp.911.pdf) | Hunyuan Team, Tencent | 表 17，12 项均值取两位为 57.79、68.24、69.33；后两列相差 1.09。 |
| WMT 2025 共享任务 | [Shy-hunyuan-MT](https://aclanthology.org/2025.wmt-1.36.pdf) | Tencent Hunyuan | 表 2 与正文的英译瑞典语、英译德语得分分别为 91.0、90.6，英译马赛语和博杰普尔语 chrF++ 分别为 27.7、40.6。 |

## 其他腾讯署名（10 篇）

| 会议 | 原文 | 作者单位（节选） | 核查记录 |
| --- | --- | --- | --- |
| ACL 2025 | [ScaleQuest](https://aclanthology.org/2025.acl-long.658.pdf#page=5) | Tencent | **差异**：表 1，DeepSeekMath-7B-RL 报 49.3，四项均值 50.25。见下。 |
| ACL 2025 | [Can’t See the Forest for the Trees](https://aclanthology.org/2025.acl-long.832.pdf#page=6) | Tencent | [后续评分器复核](../../cases/2025/acl/acl-long.832/README.md)。**待核**：引言称 GPT-4V 对 Over-Safety 样本误判率 59.9%，表 3 准确率 41.1%。若同一批样本按对错二分，误判率应为 58.9%；需确认分母。 |
| ACL 2025 | [Don’t Get Lost in the Trees](https://aclanthology.org/2025.acl-long.1167.pdf) | Tencent AI Lab | 表 1，GSM8K 上 BFS 合并状态前后 token 数之比为 2.47 / 0.88 ≈ 2.81，接近正文所说的 3 倍。 |
| ACL 2025 | [Beyond Prompt Engineering](https://aclanthology.org/2025.acl-long.1139.pdf) | Tencent | 表 1，Gemma-2-9b-pt Vanilla 前两项均值 (62.30 + 57.63) / 2 = 59.965，报 59.97。 |
| ACL 2025 | [Refuse Whenever You Feel Unsafe](https://aclanthology.org/2025.acl-long.158.pdf) | Tencent | 表 6，Mistral-7B-LoRA 的 Vanilla 和 Ours 五项均值为 75.8、13.7。 |
| ACL 2025 | [Insight Over Sight](https://aclanthology.org/2025.acl-long.872.pdf) | Tencent | 表 3，LLaVA-1.5-13B 的 (70.6 + 88.0 + 82.9) / 3 = 80.5。 |
| ACL 2026 | [Crossing the Reward Bridge](https://aclanthology.org/2026.acl-long.178.pdf) | Tencent | 表 2，RM-7B 数学五项均值 50.58、通用三项均值约 34.03，报 50.6、34.0。 |
| EMNLP 2025 | [Draft Model Knows When to Stop](https://aclanthology.org/2025.emnlp-main.844.pdf) | Tencent | 表 3，七列加速比等权均值取两位为 1.49、1.28、1.71。 |
| CVPR 2025 | [MorphFace](https://www.openaccess.thecvf.com/content/CVPR2025/papers/Mi_Data_Synthesis_with_Diverse_Styles_for_Face_Recognition_via_3DMM-Guided_CVPR_2025_paper.pdf) | Youtu Lab, Tencent；WeChat Pay Lab33, Tencent | 表 1，MorphFace 0.5M 和 1.2M 两行五项均值为 93.324、94.172，报 93.32、94.17。 |
| Findings EMNLP 2026 | [IFMTBench](https://aclanthology.org/2026.findings-emnlp.1016.pdf) | Large Language Model Department, Tencent | 表 1，54.91% + 40.99% + 4.10% = 100%，修改比例 45.09% 与正文一致。 |

## 复算两张表

在仓库根目录运行。只取四项和 Average 都齐全的行。分项和均值分别四舍五入，容差取两个半末位单位之和。

```sh
python3 gengcheck.py means checks/tencent/2025.emnlp-main.1389.csv --tol 0.01
python3 gengcheck.py means checks/tencent/2025.acl-long.658.csv --tol 0.1
```

- [CogDual 表 6，12 行](2025.emnlp-main.1389.csv)：仅第 7 行超差。`(45.66 + 31.72 + 36.54 + 52.84) / 4 = 41.69`。相对同组 SFT 的 40.43，领先从 1.51 变为 1.26，仍为该组最高。
- [ScaleQuest 表 1，23 行](2025.acl-long.658.csv)：仅第 2 行超差。`(88.2 + 52.4 + 41.4 + 19.0) / 4 = 50.25`。这是教师模型行，不是 ScaleQuest 自身成绩。

两表其他完整行均符合等权口径，但无法仅凭表格判断分项还是汇总需要修订。

## 名次和为什么只列为待核？

诗歌论文表 5：`3.32 + 3.39 + 3.86 + 4.64 + 5.16 + 5.63 + 6.33 + 6.96 + 9.40 + 9.44 + 9.56 + 9.89 = 77.58`。如果每题 12 个模型都参加、使用相同题权重且分配 1–12 名（并列取平均名次也可），各模型平均名次之和应为 78。差值 0.42 超过两位小数最多 0.06 的累计舍入误差。若存在缺评、非平均并列名次或各模型分母不同，该约束就未必成立。需逐题排名或评测脚本确认。
