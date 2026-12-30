# 第五轮：腾讯混元署名论文复核 · 2026-12-30

本轮新增九份 arXiv 版本，均有混元单位署名，不重复计入仓库或其他版本。两项主要发现是**有条件的整数量化矛盾**。没有实际逐轮日志，不能据此认定造假、少跑、删分或排名受益。复核材料仅含转录数值、程序和运行结果。

## 待澄清记录

| 论文 | 复核结果 |
| --- | --- |
| [PlanningBench](../../../cases/2026/arxiv/2605.20873/README.md) | 若同批单轮等权，GPT-5.4-xhigh 最多失败 172 题，但错误分布至少需要 238 例。 |
| [CL-bench Life](../../../cases/2026/arxiv/2604.27043/README.md) | Hy3 有 5 项与三轮完整计分不相容；三轮存在缺评也能解释。 |
| [RepoProbe](../../../cases/2026/arxiv/2608.04783/README.md) | 20 行中 5 行总分与 9:1 加权结果相差超过 0.10 个百分点。 |
| [C³-Bench](../../../cases/2025/arxiv/2505.18746/README.md) | 两行错误占比合计 99.61%、99.87%，需确认是否列全分类。 |

## 其余五篇

| 论文版本 | 已检查范围与结果 |
|---|---|
| [CL-bench v1](https://arxiv.org/pdf/2602.03587v1#page=7) | 表 2 的 50 个均值与标准差组合，按对应题数和三轮样本标准差逐格检查均有解。 |
| [HyperLogic v2](https://arxiv.org/pdf/2605.19597v2#page=1) | 表 1 跳过标注 API 拒答的 3 格，剩余 39 格三轮均值与样本标准差均有解。 |
| [VisualNeedle v2](https://arxiv.org/pdf/2605.26380v2#page=7) | 表 2 九个模型，三轮共 900 题次，开关工具的准确率、差值和工具调用数均能按精度复算。 |
| [ExplorationBench v2](https://arxiv.org/pdf/2609.30199v2#page=8) | 表 1 两域 20 行，70 题各答三次，三轨迹均值反推的中间轨迹均落在最优与最差之间。 |
| [HY3D-Bench v1](https://arxiv.org/pdf/2602.03907v1) | [映射表](https://github.com/Tencent-Hunyuan/HY3D-Bench/tree/49bbb54cb034a87fec2ea5557799531c7eaca85d)含 252,676 个不同 full-level UUID、1,252 个不同合成类别名，与规模描述相符。未检查网格内容。 |

## 如何复核

- `python3 verify.py`：Python 3.9+ 标准库，用 `life.csv`、`planning.csv` 的论文显示值跑有理数检验，两端半单位舍入边界均允许。核对 `results.txt`。`control.py` 使用另外六个 CSV 复算对照，见 `controls.txt`。这两个程序不下载数据，不重新调用模型。数据清单计数与论文转录为独立步骤，不由这两个程序验证。
- `judge_control.py` 是独立的离线模拟。下载并审阅[固定版 eval.py](https://raw.githubusercontent.com/Tencent-Hunyuan/CL-bench/f7764d281614a052a35255fb0f2abe8d636d5b3c/eval.py)，在不含凭据的断网临时环境运行 `python3 judge_control.py /path/to/eval.py`。程序核对文件指纹并替换评审服务，预期见 `judge.txt`。隔离解释器不等于安全沙箱。

[主要发现复算输出](results.txt) · [对照输出](controls.txt) · [评审模拟输出](judge.txt)
