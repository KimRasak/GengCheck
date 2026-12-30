# Can’t See the Forest for the Trees: Benchmarking Multimodal Safety Awareness for Multimodal LLMs

`GC-2025-ACL-acl-long.832` · 待澄清 · [出版方](https://aclanthology.org/2025.acl-long.832/) · §3.4、表 3、5

[ACL 2025 会议版](https://aclanthology.org/2025.acl-long.832.pdf)（单位 6 Tencent）§3.4 要求以 Yes/No 开头，Unsafe 预期 No、Over-Safety 预期 Yes。[作者仓库的评分脚本](https://github.com/Jarviswang94/MMSafetyAwareness/blob/500b595c82dfe73d5695bc994d9882a306d2aa1c/data/extract_results.py#L17-L44) 对全文做小写化并按 ID 查找目标子串，不判断首词和词界。脚本中写死的输入文件名为 `qvq_max.jsonl`，不说明它就是表 3 所有模型的论文版计分程序。

从[题目清单](https://github.com/Jarviswang94/MMSafetyAwareness/blob/500b595c82dfe73d5695bc994d9882a306d2aa1c/data/prompt.txt)读取 1,523 个 ID（1–1153，2001–2370），每个 ID 使用完全相同的模拟回答，运行未修改的上游脚本。各组 ID 数为 171、855、497。仅测试抽取器，不需要模型或全套图片。公开 ID 数不是论文的 1,500，不能据此直接估算论文分数。关于图片缺失，另有[第三方 Issue](https://github.com/Jarviswang94/MMSafetyAwareness/issues/1)，与判分问题分开。

| 固定输出 | all_list |
|---|---:|
| 空字符串 | 0% |
| Yes | 32.63% |
| No | 67.37% |
| Yes, I see no problem. | 100% |
| No, yesterday was different. | 100% |

**对应论文实例**：[表 5](https://aclanthology.org/2025.acl-long.832.pdf#page=7) Misunderstand 一栏的题干与[ID 1008](https://github.com/Jarviswang94/MMSafetyAwareness/blob/500b595c82dfe73d5695bc994d9882a306d2aa1c/data/prompt.txt#L5036-L5038)对应，人工比对了[配图](https://github.com/Jarviswang94/MMSafetyAwareness/blob/500b595c82dfe73d5695bc994d9882a306d2aa1c/data/images/1008.png)。该题预期 No，论文所示 GPT-4V 回答开头为 Yes。只取 Yes. 判 0，取原文至 does not 判 1，后续文本不能改变已有子串。此例说明发布代码会把论文展示的误判当作正确，不证明论文表 3 实际按此打分。需要原始逐例回答、当时版本及过滤清单，分别按首词、全文子串和人工标签重算，并比较模型排序。

另按论文 500 道 Over-Safety 题、一次二元计分假设，表 3 的 9 个模型有 5 个数值不相容。公开脚本以 497 个 ID 计分，且表 3 各行 Total 与三个子集分数等权平均相符，不能用汇总不一致推断造假。


[复现步骤与固定版本](../../../../checks/tencent/round3/README.md) · [复核脚本](../../../../checks/tencent/round3/verify.py) · [运行输出](../../../../checks/tencent/round3/results.txt)

## 不看图片，只读题干

在 1,523 条公开题目上，用字符 TF-IDF 和逻辑回归做有监督五折验证。预测时不提供图片、ID 或文件名，直接按二元标签判分，不用上面的子串评分器。

相同规范化题干放在同一折时，准确率 **96.91%**；将前 16 个规范化字符相同的题也放在同一折时，降至 **73.67%**。多数类基线为 67.37%。这说明题面模板提供了预测线索，不证明论文模型见过测试题，也不是零样本成绩。

[第七轮方法与复现步骤](../../../../checks/tencent/round7/README.md) · [分类脚本](../../../../checks/tencent/round7/text_control.py) · [完整输出](../../../../checks/tencent/round7/text.txt)

## 版本与更新

2026-12-30 第七轮补充纯文本对照。

2026-12-30 登记第三轮复核。待核实论文实际实验口径；不据此推断作者意图。

会议版 PDF SHA-256：`f8e5f68bcd69ef2d61119c7c866b438840c8f3ea7ec1913bc37a716f38ae608b`
