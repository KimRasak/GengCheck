# GengCheck｜耿同学查论文

开源论文核查工具：复算表格均值、检查指标一致性、比对 PDF 实验曲线。非官方项目。

[论文复核记录](cases/README.md) · [数据索引](cases/index.csv) · [使用指南](USAGE.md) · [提交与更正](cases/TEMPLATE.md)

## 腾讯署名论文抽查

抽查 26 篇，其中 11 篇署名混元。下表列出有发现或待澄清的 7 篇，点击论文名查看证据。

| 论文 | 核查状态 | 主要发现 |
| --- | --- | --- |
| [POET](checks/tencent/poet/README.md) | 脚本已复现 | 模拟调用失败 10 次仍得满分；默认评测包含全部 7,560 个公开训练组。论文实验是否受影响尚不明确。 |
| [Stream3D-VLM](checks/tencent/stream3d.md) | 作者已确认 | 4B 模型训练混入 Forward 测试数据，作者宣布决定撤稿。 |
| [长文本翻译](checks/README.md) | 已复算 | 正文将 GPT-3.5（30.48）与腾讯翻译（30.29）的均分写反。 |
| [CogDual](checks/tencent/2025.emnlp-main.1389.csv) | 已复算 | 表 6 的 CogDual-RL 报 41.94，四项等权均值为 41.69。 |
| [ScaleQuest](checks/tencent/2025.acl-long.658.csv) | 已复算 | 表 1 的 DeepSeekMath-7B-RL 报 49.3，四项等权均值为 50.25。 |
| [MMSafeAware](https://aclanthology.org/2025.acl-long.832.pdf#page=6) | 待澄清 | 准确率与误判率合计 101%，需确认分母是否相同。 |
| [SAGE](https://aclanthology.org/2026.findings-acl.1905.pdf#page=6) | 待澄清 | 摘要一致率为 85.3%，表 1 列出 82.65% 和 95%，需确认汇总方式。 |

[首批记录](checks/README.md) · [第二批记录](checks/tencent/README.md) · [待查论文](checks/tencent/pending.md)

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
