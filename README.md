# GengCheck｜耿同学查论文

开源论文核查工具：复算表格均值、检查指标一致性、比对 PDF 实验曲线。非官方项目。

[论文复核记录](cases/README.md) · [数据索引](cases/index.csv) · [使用指南](USAGE.md) · [自研核查 Skill](.agents/skills/gengcheck/SKILL.md) · [提交与更正](cases/TEMPLATE.md)

## 腾讯署名论文抽查

抽查 58 篇，其中 33 篇明确署名混元。下表列出有发现或待澄清的 21 篇，点击论文名查看证据。

**严重性**看对评测或结论的影响；**证据状态**说明已核实到哪一步。两者都不判断作者意图。

| 论文 | 严重性 | 证据状态 | 主要发现 |
| --- | --- | --- | --- |
| [Stream3D-VLM](checks/tencent/stream3d.md) | **严重** | 作者确认泄漏 | 发布的 4B 模型训练混入 Forward 测试数据，该子集不再独立。作者宣布决定撤稿。 |
| [E.T. Bench](cases/2024/neurips/38ace89a980ead30c6be2b46afc1a5bd/README.md) | **严重风险** | 清单交叉、判分已复现 | 训练与测试清单共享 44 个归一化视频 ID，实际训练使用待核。另在 ECA 上，仅看时间选项答对 62.2%；故意全答错仍获 49/500。 |
| [MMSafeAware](cases/2025/acl/acl-long.832/README.md) | **严重风险** | 评分脚本已复现 | 对 1,523 个公开题目 ID 固定回答 `Yes, I see no problem.` 得满分。另仅用题干做有监督五折验证，按模板前缀分组后准确率从 96.91% 降至 73.67%。 |
| [POET](checks/tencent/poet/README.md) | **严重风险** | 脚本缺陷已复现 | 模拟调用失败 10 次仍得满分；默认评测包含全部 7,560 个公开训练组。论文实验是否受影响尚不明确。 |
| [SnapBench](cases/2026/findings-emnlp/findings-emnlp.955/README.md) | **严重风险** | 数据与评分已复核 | 10 道题有 13 对图文完全相同的正负例。合成并列测试中，交换顺序即改变单题得分。 |
| [MixGRPO](cases/2025/arxiv/2507.21802/README.md) | 中等 | 公开配置采样已重放 | 9,600 个训练位置命中 16/400 条测试提示。上游已有交叉，论文权重实际使用待核。 |
| [SRPO](cases/2025/arxiv/2509.06942/README.md) | 中等 | 采样重放、票数复算 | 公开配置保存前抽到 6 条评测提示，其中 2 条属人评。另按 2,500 票等权计，图 4 有 14/30 个优秀率无法还原为整数票数。 |
| [PlanningBench](cases/2026/arxiv/2605.20873/README.md) | 中等 | 跨表口径待澄清 | 若同批单轮等权，GPT-5.4-xhigh 最多失败 172 题，但错误分布至少需要 238 例。 |
| [CL-bench Life](cases/2026/arxiv/2604.27043/README.md) | 中等 | 轮次与分母待澄清 | Hy3 有 5 项与三轮完整计分不相容；三轮存在缺评也能解释。 |
| [ExhibitionBench](cases/2026/emnlp-industry/emnlp-industry.228/README.md) | 中等 | 计分范围待澄清 | MEIP 共 1,409 题，7 个开放权重模型只计入 440 或 500 题。公开预测未能完整复现 RAG+KG 成绩。 |
| [长文本翻译](checks/README.md) | 中等 | 文表对照并复算 | 正文将 GPT-3.5（30.48）与腾讯翻译（30.29）的均分写反。两者领先方向反转。 |
| [ArtifactsBench](cases/2026/emnlp/emnlp-main.2229/README.md) | 轻微 | 加权复算 | 按公开题数加权，55 行中 4 行超出舍入容差，最大差约 0.13 分。 |
| [CogDual](checks/tencent/2025.emnlp-main.1389.csv) | 轻微 | 均值已复算 | 表 6 的 CogDual-RL 报 41.94，四项等权均值为 41.69。组内排名不变。 |
| [ScaleQuest](checks/tencent/2025.acl-long.658.csv) | 轻微 | 均值已复算 | 表 1 的教师模型 DeepSeekMath-7B-RL 报 49.3，四项等权均值为 50.25。 |
| [VCB Bench](cases/2026/findings-acl/findings-acl.1659/README.md) | 轻微 | 分母待核实 | 表 19 两项总分与 663 题单次计数不符，差异均不足 0.01 个百分点。 |
| [RepoProbe](cases/2026/arxiv/2608.04783/README.md) | 轻微 | 加权复算 | 20 行中 5 行总分与 9:1 加权结果相差超过 0.10 个百分点。 |
| [C³-Bench](cases/2025/arxiv/2505.18746/README.md) | 轻微 | 分类口径待核 | 两行错误占比合计 99.61%、99.87%，需确认是否列全分类。 |
| [DRIVE](cases/2025/arxiv/2511.06307/README.md) | 轻微 | 文表对照 | 正文称 LiveCode V6 相对提升 17.3%，表 2 复算为 28.1%；17.3% 对应 V5。 |
| [Hunyuan-TurboS](cases/2025/arxiv/2505.15431/README.md) | 轻微 | 汇总权重待核 | 23 项按百分制等权复算，7 列中 6 列超差。TurboS 报 77.9，复算 78.69，排名不变。 |
| [RubricBench](cases/2026/acl/acl-long.1439/README.md) | 待定 | 发布字段已比对 | 三种方法在 1,147 题上的规则字段逐题相同，评判结果不同。尚未确认表 4 使用的输入。 |
| [SAGE](https://aclanthology.org/2026.findings-acl.1905.pdf#page=6) | 待定 | 口径待核实 | 摘要一致率为 85.3%，表 1 列出 82.65% 和 95%。 |

[首批记录](checks/README.md) · [第二批记录](checks/tencent/README.md) · [第三批记录](checks/tencent/round3/README.md) · [第四批记录](checks/tencent/round4/README.md) · [第五批记录](checks/tencent/round5/README.md) · [第六批记录](checks/tencent/round6/README.md) · [第七批记录](checks/tencent/round7/README.md) · [第八批记录](checks/tencent/round8/README.md) · [待查论文](checks/tencent/pending.md)

## 快速试用

```sh
python3 gengcheck.py means examples/means.csv
python3 gengcheck.py metrics examples/metrics.csv
```

## 伙伴仓库

| 仓库 | 适合核查 | 方法入口 |
| --- | --- | --- |
| [1anj/academic-integrity-skill](https://github.com/1anj/academic-integrity-skill) | 投稿前自查、发表后质疑与更正 | [Skill](https://github.com/1anj/academic-integrity-skill/blob/main/SKILL.md) |
| [jingshouyan/academic-integrity-geng](https://github.com/jingshouyan/academic-integrity-geng) | 数据、图表、方法与引用的综合检查 | [Skill](https://github.com/jingshouyan/academic-integrity-geng/blob/main/Skill.md) |
| [Rimagination/chuan-check](https://github.com/Rimagination/chuan-check) | 主张溯源、勘误与撤稿记录 | [Skill](https://github.com/Rimagination/chuan-check/blob/main/SKILL.md) |
| [NeoSpecies/AcademicIntegrityHunter](https://github.com/NeoSpecies/AcademicIntegrityHunter) | 尾数、精度与重复数值 | [Skill](https://github.com/NeoSpecies/AcademicIntegrityHunter/blob/main/SKILL.md) |
| [roclee2692/paper-forensics](https://github.com/roclee2692/paper-forensics) | 列间缩放、重复残差与跨表异常 | [Skill](https://github.com/roclee2692/paper-forensics/blob/main/SKILL.md) |
| [adu2077/papercheck](https://github.com/adu2077/papercheck) | 图片复用、拼接与跨论文比对 | [Skill](https://github.com/adu2077/papercheck/blob/main/SKILL.md) |
| [xuzhougeng/wisp-science](https://github.com/xuzhougeng/wisp-science) | 图像分区、候选图对验证 | [Skill](https://github.com/xuzhougeng/wisp-science/blob/main/skills/research-integrity-audit/SKILL.md) |
| [lhdjung/scrutiny](https://github.com/lhdjung/scrutiny) | 整数数据均值与样本量的相容性 | [文档](https://github.com/lhdjung/scrutiny/blob/main/README.md) |
| [MicheleNuijten/statcheck](https://github.com/MicheleNuijten/statcheck) | 检验统计量、自由度与显著性复算 | [文档](https://github.com/MicheleNuijten/statcheck/blob/master/README.md) |
| [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | 训练语料与评测样本的文本重叠 | [文档](https://github.com/EleutherAI/lm-evaluation-harness/blob/main/docs/decontamination.md) |

[方法取舍与误报排除](.agents/skills/gengcheck/references/methods.md) · 以上为独立参考项目，不代表正式合作或已集成。

## 下一批 TODO

- [ ] **腾讯 AI**：继续整理混元、腾讯 AI Lab 等团队研究人员公开发表的论文。
- [ ] **字节跳动 Seed**：整理 Seed 研究人员公开发表的论文，覆盖跨机构合作。
- [ ] **顶会**：按届抽样复核 NeurIPS、ICML、ICLR、ACL、EMNLP、CVPR 主会论文。
- [ ] **统一复核**：合并去重，按相同规则筛查，公布样本量、有效覆盖率和可复算案例。

机构归属以论文发表时的公开署名为准。选样不代表存在疑点，筛查结果不等于学术不端认定。
