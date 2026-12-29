# ExhibitionBench: A Multi-Source, Multi-Task Benchmark for Evaluating LLMs as Exhibition Curation Assistants

`GC-2026-EMNLP-Industry-emnlp-industry.228` · 待澄清 · [出版方](https://aclanthology.org/2026.emnlp-industry.228/) · §3.2、表 3、附录 B

[EMNLP 2026 Industry 论文](https://aclanthology.org/2026.emnlp-industry.228.pdf#page=3)首页署名 Yuanbao Team, Tencent。§3.2 介绍 MEIP 1,409 题。[附录 B](https://aclanthology.org/2026.emnlp-industry.228.pdf#page=10)说明按成功解析的结果计分。因此有效数不足并非独立的违规证据。问题在于[表 3](https://aclanthology.org/2026.emnlp-industry.228.pdf#page=4)没有逐行分母，不宜默认这些分数来自同一题集。

- [公开汇总 CSV](https://github.com/mengze-hong/ExhibitionBench/blob/60be837d9973d98840afc210ccdaeb39896c0283/results/tables/sota_main_table_shot0.csv)：表 3 的七个开放权重模型中，六个 `meip_n=500`，Qwen3-8B 为 440；例如 GPT-5.2 为 1,409。不能凭计数认定取了前 500 题，或推断具体丢弃原因。
- [作者修订记录](https://github.com/mengze-hong/ExhibitionBench/commit/a057f65502c39256b734d07ef5d54d5f0b60042a)提到从小样本改为完整版。[旧文件](https://github.com/mengze-hong/ExhibitionBench/blob/60be837d9973d98840afc210ccdaeb39896c0283/results/meip_gpt-5.2_shot0.json)中 GPT-5.2 的 MRR 是 0.7459（500），[v3fixed 文件](https://github.com/mengze-hong/ExhibitionBench/blob/60be837d9973d98840afc210ccdaeb39896c0283/results/meip_gpt-5.2_shot0_v3fixed.json)是 0.6189（1,409），分居 Qwen2.5-72B 的 0.7332（500）两侧。说明比较对版本敏感；不能把差距全归于样本量，或声称两个 500 题运行使用相同 ID。
- [公开预测](https://github.com/mengze-hong/ExhibitionBench/tree/60be837d9973d98840afc210ccdaeb39896c0283/results/baselines_pred)：按[官方独立评测函数](https://github.com/mengze-hong/ExhibitionBench/blob/60be837d9973d98840afc210ccdaeb39896c0283/evaluation/meip_eval.py#L239-L267)的重复 ID 保留最后一条、缺预测不计规则重算。RAG+KG 的 634 行有 500 个唯一 ID，仅 400 个与当前题库匹配；这 400 个候选集合均一致。Hit@1 = 338/400 = 0.845，MRR = 0.906843，表 3 为 0.853、0.911。对照 SBERT 也仅匹配 400 个，但复算 0.780、0.858641，取三位即论文值。仅反映现有材料的复现范围，未证实 RAG+KG 预测文件是最终版。
- 独立检查：表 3 RAG+KG 的 ECD Macro 为 0.593。若四级各 125 个全部计入、一次二元判定，则宏平均分母为 500，0.593×500=296.5，三位小数舍入区间也无整数解。缺评导致的各级分母变化可以解释。需各模型逐题 ID、有效分母、失败原因及生成论文表的预测版本。

## 复核与更新

[复现步骤](../../../../checks/tencent/round4/README.md) · [脚本](../../../../checks/tencent/round4/verify.py) · [运行结果](../../../../checks/tencent/round4/results.txt)

2026-12-30 登记。以上为公开版本的核查结果，未核实原始实验日志，不推断作者意图。

会议版 PDF SHA-256：`e14f07b9fc276ed61c0a4a3f117d684a978315c8b8d22b2be22d4bbccb677e73`
