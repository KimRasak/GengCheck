# 第六轮：腾讯署名的训练方法、模型和推理加速论文 · 2026-12-30

新增 10 篇非基准构建论文。按首页明确写出 Hunyuan 的有 8 篇；另两篇分别署名 Tencent HY Team、Large Language Model Department, Tencent，不据模型名扩大统计。只检查指定版本的主张，没有重跑训练或取到内部人评记录。以下数值差异不直接证明有意操纵。

## 复核记录

| 论文 | 状态 | 结果 |
| --- | --- | --- |
| [SRPO](../../../cases/2025/arxiv/2509.06942/README.md) | 待澄清 | 按每题 5 人、共 2,500 票等权计，图 4 有 14/30 个优秀率无法还原为整数票数。 |
| [DRIVE](../../../cases/2025/arxiv/2511.06307/README.md) | 待澄清 | 正文称 LiveCode V6 相对提升 17.3%，表 2 复算为 28.1%；17.3% 对应 V5。 |
| [Hunyuan-TurboS](../../../cases/2025/arxiv/2505.15431/README.md) | 待澄清 | 23 项按百分制等权复算，7 列中 6 列超差。TurboS 报 77.9，复算 78.69，排名不变。 |
| [MixGRPO](../../../cases/2025/arxiv/2507.21802/README.md) | 待澄清 | v7 表 1 每轮耗时 149.326 秒，正文为 150.839 秒，与 v1 表格相同。 |
| [HunyuanOCR-1.5](../../../cases/2026/arxiv/2607.04884/README.md) | 已解释 | 按整轮耗时计算吞吐量，可以复算 2.14 倍加速。 |

## 其余五篇

| 论文 | 复核项目与结果 |
|---|---|
| [SAGE-GRPO v1](https://arxiv.org/pdf/2603.21872v1#page=7) | 表 2 共 19 行 Overall 均与 VQ+MQ+TA 的差不超过 0.0001。B 组训练奖励权重和展示总分应分开看。若 29 人各评 32 题，表 3 九个胜率均有整数解。 |
| [FlashVDM v2](https://arxiv.org/pdf/2503.16302v2#page=8) | 表 3 解码 22.33/0.491≈45.48 倍，表 2 整体生成 34.85/1.041≈33.48 倍，与超过 45 倍、32 倍相容。 |
| [HiLS-Attention v1](https://arxiv.org/pdf/2607.02980v1#page=16) | 图 6 是对数轴。按 10^((完整注意力柱端点−HiLS 柱端点)/相邻十倍刻度宽) 还原 14 个比值，允许图形读取误差 0.001 和标注舍入。512K 处 13.474 和 15.704，与 13.5×/15.7× 相符。 |
| [HY-MT1.5 v1](https://arxiv.org/pdf/2512.24092v1#page=7) | 表 2 人评均值不等于双向平均，但六行都能由同一权重 32.5%/67.5% 在误差 0.005 内解释。这是可行解释，不是声称实际权重如此。 |
| [Hy-MT2 v2](https://arxiv.org/pdf/2605.22064v2#page=10) | 表 4 的单约束与多约束按 4,506、2,838 加权，18 行总分最大绝对差 0.00444 个百分点。 |

## 复现

从本目录运行 `python3 verify.py`，脚本 使用标准库读取同目录下七份 CSV 和脚本内的对照数字，输出对照 [results.txt](results.txt)。[hashes.txt](hashes.txt) 给出各版本 PDF 的 SHA-256；`sr1`、`sr2`、`SRPO` 分别指 SRPO v1、v2、v3。`python3 figures.py <PDF目录>` 使用 PyMuPDF 1.26.5 复查三版图 4 标签、HiLS 图 6 柱端点，预期见 [figures.txt](figures.txt)。输入不含未公开材料。使用 GengCheck 的 extract.py、match.py 对十份指定版本额外筛查曲线：仅 MixGRPO 与 HunyuanOCR 有可用路径，粗糙度过滤后 40 条，未命中相似曲线或随机数参考库。该结果不涵盖光栅图，不能说明其他图没有问题。

[数值复算脚本](verify.py) · [图形复核脚本](figures.py) · [HiLS 坐标](hils.csv) · [SAGE-GRPO 转录](sage.csv) · [Hy-MT2 转录](hy-mt2.csv)
