# VCB Bench: An Evaluation Benchmark for Audio-Grounded Large Language Model Conversational Agents

`GC-2026-Findings-ACL-findings-acl.1659` · 待澄清 · [出版方](https://aclanthology.org/2026.findings-acl.1659/) · 表 1、19、20

表 19 按表 1 计数，Kimi-Audio 六项合计 500/663≈75.4148%，报 75.42%；Baichuan-Audio 491/663≈74.0573%，报 74.05%。均不足 0.01 个百分点，先核查二次舍入和有效分母。表 20 七行均与分项计数相容。

假设每题只计一次且等权，按各分项百分比乘以对应题数再除以 100，取唯一能舍入回原值的整数。表 1 六项题数为 146、170、84、64、40、159。表 19 两行依次还原为 (131,135,60,52,15,107)、(128,123,56,41,11,132)。汇总值可在仓库根目录复核：

```sh
python3 .agents/skills/gengcheck/scripts/count_range.py 663 75.42% 74.05%
```

两项均应显示 `incompatible`；这只排除固定 663 题、单次二元计分、最后一步舍入的口径。

## 版本与更新

2026-12-30 登记第三轮复核。待核实论文实际实验口径；不据此推断作者意图。

会议版 PDF SHA-256：`b8cd0faf8833ee67efe518107042c1e0fac1c0e47b7961de5bcae9f9e49b093b`
