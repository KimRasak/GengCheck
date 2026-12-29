# POET：评审失败为何得满分？

2026-12-29 独立核查。[EMNLP 2026 论文](https://aclanthology.org/2026.emnlp-main.1534.pdf) *From Poetry Parties to Poetry Critics* 首页单位 2 为 Tencent Hunyuan Multimodal Department。本次查的是 Poetry-Tree 排序评测，与此前表 5 的生成榜名次和是不同问题。

**结论：固定版本的官方脚本存在可复现的错误计分，默认输入也不是论文描述的留出测试集。未取得作者实际运行参数、逐组输出或重试日志，不能断言论文成绩由这些行为产生，更不能据此认定故意造假。**

## 1. 无模型输出，仍可获得满分

用一条含五个待评节点的合成路径，运行公开的 `rank_tree.py`，替换模型客户端使每次请求均抛错。使用全新输出目录、`batch` 模式、无专家示例。10 次调用全部失败，输出中 `reviews` 的 `rank` 却为 `[1,2,3,4,5]`。将它与 `position` 交给原脚本的两个评分函数，得到 **Accuracy 1.0、Spearman 1.0**。没有调用真实模型，也没把模拟失败次数当作论文实际失败次数。

- [展开树时](https://github.com/Tencent/digitalhuman/blob/989eb4c9d787f411abc0bbb68533f4f4a55f3f12/POET/experiments/tree_rank/rank_tree.py#L80-L116)按深度写入 `position`。构造提示只[打乱副本](https://github.com/Tencent/digitalhuman/blob/989eb4c9d787f411abc0bbb68533f4f4a55f3f12/POET/experiments/tree_rank/rank_tree.py#L496-L503)，原始顺序仍是标准答案顺序。
- [重试与回退](https://github.com/Tencent/digitalhuman/blob/989eb4c9d787f411abc0bbb68533f4f4a55f3f12/POET/experiments/tree_rank/rank_tree.py#L1272-L1338)：没有有效排名时，按未打乱的列表从 1 编号。[汇总](https://github.com/Tencent/digitalhuman/blob/989eb4c9d787f411abc0bbb68533f4f4a55f3f12/POET/experiments/tree_rank/rank_tree.py#L754-L785)对非空 `reviews` 计算分数，不检查是否使用了回退。应单列失败率，并区分无效输出与模型预测。

## 2. 论文和代码对 Accuracy 的定义不同

[第 6 页 Metrics](https://aclanthology.org/2026.emnlp-main.1534.pdf#page=6)按整组次序完全正确的组数占比定义；[代码](https://github.com/Tencent/digitalhuman/blob/989eb4c9d787f411abc0bbb68533f4f4a55f3f12/POET/experiments/tree_rank/rank_tree.py#L630-L635)按每组排对位置的单首比例打分，再对组取均值。例如只交换前两首，论文定义得 0，代码得 **0.6**。

这直接影响如何读 [表 2](https://aclanthology.org/2026.emnlp-main.1534.pdf#page=7)：若按 §4.1.1 的 1,000 组各计一次，整组准确率步长为 0.001。`0.8164 × 1000 = 816.4`，不可能是整数个全对组。表 2、[表 11–13](https://aclanthology.org/2026.emnlp-main.1534.pdf#page=14) 共 16 个 Accuracy 中有 12 个不满足这个条件（逐表 2、3、3、4 个）。逐首计分、不同有效分母或多轮平均都是可能解释。不能把 81.64% 解读成已证明 81.64% 的整组全对。

## 3. 默认输入包含全部公开训练组

[复现说明](https://github.com/Tencent/digitalhuman/blob/989eb4c9d787f411abc0bbb68533f4f4a55f3f12/POET/README.md#L141-L173)指向[公开数据](https://huggingface.co/datasets/Zihao1/Poet-4B_training_data/tree/ef8851e672066f405bd4906525021605a30cae30)。[启动脚本](https://github.com/Tencent/digitalhuman/blob/989eb4c9d787f411abc0bbb68533f4f4a55f3f12/POET/experiments/tree_rank/run_eval.sh)未设置 `INPUT_JSON` 时用整棵树，默认模型是 GPT-4o，不是 Poet-4B。调用原脚本展开函数后，逐组比对 Parquet 中的 `group_id` 和按 `gold_ranks` 还原的完整诗文序列，去除首尾空白，不做模糊匹配。

| 来源 | 总组数 | 每组 5 首 | 每组 4 首 | ID 和有序全文均匹配默认输入 |
| --- | ---: | ---: | ---: | ---: |
| 默认树 | 9,468 | 9,396 | 72 | — |
| 公开 train | 7,560 | 7,506 | 54 | 7,560 |
| 公开 test | 990 | 972 | 18 | 990 |

[论文 §4.1.1](https://aclanthology.org/2026.emnlp-main.1534.pdf#page=5) 与表 6 描述训练 8,468 组、测试 1,000 组，每个测试组 5 首。公开文件无法直接还原该划分。**两个 Parquet 之间组 ID 交集和忽略顺序后的整组文本交集均为 0。** 问题是默认评测入口不筛选测试组，不是声称两个文件直接重叠，也没有证明实际训练见过测试集。

另有 15 个公开测试组、25 个训练组在组内给相同诗文不同名次。例如测试组 `11-1` 的候选 3 和 5 全文相同，标准名次分别是 2 和 4。仅凭诗文质量无法区分这一对。

## 离线复核

在仓库根目录执行。下载步骤需要联网；审阅上游代码后再执行。脚本核对五个文件的 SHA-256，运行固定版本的上游 Python 文件（不运行 shell 文件）。建议使用一次性、无凭据环境。Python 隔离模式不是安全沙箱。

```sh
set -eu
d=$(mktemp -d)
code=https://raw.githubusercontent.com/Tencent/digitalhuman/989eb4c9d787f411abc0bbb68533f4f4a55f3f12/POET/experiments/tree_rank
data=https://huggingface.co/datasets/Zihao1/Poet-4B_training_data/resolve/ef8851e672066f405bd4906525021605a30cae30
for f in rank_tree.py run_eval.sh; do curl -fsSL "$code/$f" -o "$d/$f"; done
for f in poetry_tree.json poet_tree_train.parquet poet_tree_test.parquet; do curl -fsSL "$data/$f" -o "$d/$f"; done
python3 -m venv "$d/env"
"$d/env/bin/python" -m pip install duckdb==1.4.5
"$d/env/bin/python" checks/tencent/poet/audit.py "$d"
```

要确认对论文成绩的实际影响，需要论文版本的评测代码、测试组清单、保留原始响应与失败标志的逐组日志，再分别按整组和逐首计分。最终排名与金标准相同本身不能说明发生过回退。
