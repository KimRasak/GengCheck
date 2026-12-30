# RepoProbe: Benchmarking Architecture-Aware Repository Comprehension with Checklists

`GC-2026-arXiv-2608.04783` · 待澄清 · [arXiv v2](https://arxiv.org/abs/2608.04783v2) · 表 3

表 3，若同批同权，Overall=0.9×Knowledge+0.1×Clarity，20 行中 5 行偏差超过 0.10 个百分点，最大 Gemini 3 Pro 51.3 vs 51.49。[公开清单](https://github.com/Tencent-Hunyuan/RepoProbe/blob/5ac4212c5e26f9d0104d16f379cff727d9c35a1e/dataset/gemini-cli.csv)的 gemini-cli-2 四项上限 3+3+2+1=9 而非 10。需核对实际权重及评分失败过滤。

## 复核与更新

2026-12-30 登记。仅核对指定版本，未取得原始实验日志，不推断作者意图。

PDF SHA-256：`1136993ef7ba5372965db523a152d75472f471de30c605354ca16b6b258c377e`

[转录数据](../../../../checks/tencent/round5/repo.csv) · [复算脚本](../../../../checks/tencent/round5/control.py) · [第五轮复核说明](../../../../checks/tencent/round5/README.md)
