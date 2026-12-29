# 腾讯署名论文第三轮复核 · 2026-12-30 登记

回查 2 篇，新增 4 篇（混元 2、腾讯元宝 1、腾讯 AI Lab 1）。按论文首页署名统计，含合作论文。脚本和公开样例的行为不等同于论文实际运行记录。

| 论文 | 范围 | 结果 |
| --- | --- | --- |
| [MMSafeAware](../../../cases/2025/acl/acl-long.832/README.md) | 回查 | 评分器对子串误判，固定回答可满分。 |
| [RubricBench](../../../cases/2026/acl/acl-long.1439/README.md) | 回查 | 三方法样例的规则字段逐题相同，最终评判并不相同。 |
| [ArtifactsBench](../../../cases/2026/emnlp/emnlp-main.2229/README.md) | 新增 | 按公开题数加权，55 行中 4 行偏差超过 0.01。 |
| [VCB Bench](../../../cases/2026/findings-acl/findings-acl.1659/README.md) | 新增 | 两项总分与固定分母不符，差异不足 0.01 个百分点。 |

## 未列为异常的对照

| 会议版 | 方法与结果 |
|---|---|
| [RuVerBench，EMNLP 2026，混元](https://aclanthology.org/2026.emnlp-main.2192.pdf#page=5) | 表 2 两域共 38 行含随机对照，四类均分误差均不超过 0.05 分。用[发布数据](https://github.com/THU-KEG/RuVerBench/tree/0af0256870d6322490c7ab15eb6370779b898a37/results)分正负样本穷举可能的平衡准确率，144 项均有整数解。 |
| [UXBench，EMNLP 2026，腾讯元宝](https://aclanthology.org/2026.emnlp-main.1683.pdf#page=8) | 表 3 Task 3 的 26 项中 12.7%、6.9%、9.9% 与固定 500 次二元计分不相容。但[评分代码](https://github.com/mengze-hong/UXBench/blob/e0dc29659648c718b32058a30d03245a86ece234/scripts/grm_judge/run_grm_judge_task3.py#L400-L446)按有效回答计分，如 63/498 可显示为 12.7%。不作为异常认定；表 9 全部 15 组胜负平可还原为 500 次。 |

## 复现 MMSafeAware 与 RubricBench

[脚本](verify.py) · [预期输出](results.txt) · Python 3 标准库和 curl。

将 `verify.py` 放到空目录，运行 `python3 verify.py --fetch-only` 下载固定版本。审阅下载的 `MMSafetyAwareness-extract_results.py` 后，在隔离断网环境执行 `python3 verify.py`，与 `results.txt` 对照。脚本会校验上游评分器 SHA-256，在临时目录用合成输出运行它；`-I -S` 不代替系统沙箱。数据和论文不放入公开仓库。
