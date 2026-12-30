# 第四轮腾讯署名论文复核 · 2026-12-30

新增 9 篇（两篇 ACL Anthology 收录论文，七份 arXiv 版本；不据此断言正式发表状态）。优先核验可直接取得的数据与代码。观察的是指定版本，不是对作者意图的判定。

## 两项待澄清记录

| 论文 | 核查结果 |
| --- | --- |
| [SnapBench](../../../cases/2026/findings-emnlp/findings-emnlp.955/README.md) | 10 道题中有 13 对图文相同、正负标签相反的候选。合成并列测试不代表真实模型排名。 |
| [ExhibitionBench](../../../cases/2026/emnlp-industry/emnlp-industry.228/README.md) | MEIP 同表计分题数不一，公开预测只能部分对应当前题库。 |

## 其余七篇定向抽查

| 版本 | 检查结果 |
|---|---|
| [RVMS-Bench v1](https://arxiv.org/pdf/2602.10159v1#page=8) | §4.2 明示 Model+Rule 仅含 G 的五类，Rule Only 有九类。表 1 GPT-5.2 直接相减为 33.8−9.8=24.0 个百分点；仅取共同的 G/GK/GKA/GKT/GKTA 五列等权，33.72−14.32=19.40。Gemini-3-Pro 同口径为 36.86 而非直接相减的 36.4。九个模型的改善方向均不变。只用显示值，未取得有效样本分母。 |
| [CUARewardBench v1](https://arxiv.org/pdf/2510.18596v1#page=9) | 表 2 四列求和为 139/133/182/164。表 4 非投票的 13 行有 4 行在固定 139 正、133 负的假设下无法同时满足五项指标；按[代码](https://github.com/Tencent/CUARewardBench/blob/33a04c96b86cea643f9d396e4879f778717fb923/cuarewardbench/core/metrics_calculator.py#L101-L133)允许失败样本保留在 OA 分母、排除出分类分母后，全部可解。例：第一行 TP=104、TN=65、FP=67、FN=35、另 1 个负例失败。是可行解释，不是还原真实日志。 |
| [HunyuanVideo 1.5 v2](https://arxiv.org/pdf/2511.18870v2#page=10) | 表 5、6 共 8 列四类结果合计 99.99%–100.01%；HY Better 减 Other better 均为报告的净胜率。存在多位评审，不能直接把 300 个输入当成 300 张票。 |
| [Video-IFBench v1](https://arxiv.org/pdf/2608.25529v1#page=7) | 依据公式 1，全部约束通过率 TISR 不应超过平均通过率 TCSR。表 1 的 38 行 × 5 组均满足；两项最佳模型差为 6.9、8.4，与正文一致。 |
| [E.T. Bench v1](https://arxiv.org/pdf/2409.18111v1#page=16) | 表 7 的 14 个训练子集求和为 163,880，与合计一致。本轮未验证训练内容，后续见[第七轮清单比对](../round7/README.md)。 |
| [OmniCapBench v1](https://arxiv.org/pdf/2610.12458v1#page=5) | 表 2 的五个总数分别除以 786，取两位得到 7.40、14.53、49.82、8.32、6.83。SGC 是多个分量的均值，不用二元比例约束。 |
| [ORAV v1](https://arxiv.org/pdf/2609.34843v1) | 表 13 配对差为 86.97−79.52=7.45 和 82.09−71.89=10.20。两行用不同有效对，不能直接和总体 86.08% 混比。首页单位为 Tencent Hy，单列，不按全称 Hunyuan 统计。 |

## 复现前两篇的公开材料核对

在空目录中使用 `verify.py`。下载时需要 curl；运行时使用 Python 3 和 NumPy（核查环境为 Python 3.9.6、NumPy 2.0.2）。先运行 `python3 verify.py --fetch-only`，审阅下载的 SnapBench 加载器、条件与指标模块，再在隔离断网环境运行 `python3 verify.py`，对照 `results.txt` 和 `pairs.csv`。不使用 `-O`，脚本有断言。脚本导入固定版本、哈希校验后的上游模块，不调用真实模型。其余七篇按上表公式核对，未包含在该脚本中。


[复核脚本](verify.py) · [预期输出](results.txt) · [冲突样本清单](pairs.csv)

在仓库根目录执行（工作目录与仓库分离）：

```sh
repo="$PWD/checks/tencent/round4"
work=$(mktemp -d)
cd "$work"
python3 "$repo/verify.py" --fetch-only
# 审阅 SnapBench/snapbench/ 下的模块后，在隔离环境中执行
python3 "$repo/verify.py" > actual.txt
diff -u "$repo/results.txt" actual.txt
diff -u "$repo/pairs.csv" pairs.csv
```
