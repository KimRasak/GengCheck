# Hunyuan-TurboS: Advancing Large Language Models through Mamba-Transformer Synergy and Adaptive Chain-of-Thought

`GC-2025-arXiv-2505.15431` · 待澄清 · [arXiv v3](https://arxiv.org/abs/2505.15431v3) · 摘要、表 4

[技术报告 v3 表 4](https://arxiv.org/pdf/2505.15431v3#page=15)与摘要。按说明将 AlignmentBench、MTBench 两项 10 分制乘 10，再平均 23 项。给足分项和最终值的舍入误差，容差为 (21×0.05+2×0.5)/23+0.05≈0.1391。七列有六列超出；TurboS 复算 78.687，报 77.9，**报告值低于复算**。Claude 3.7 复算 67.3435，报 69.4。七个模型整体排名未变。若实际按类别或另设权重，需要权重清单；不能由此推断腾讯成绩虚高。[转录](../../../../checks/tencent/round6/turbo.csv)

## 复核与更新

2026-12-30 登记。23 项按百分制等权复算，7 列中 6 列超差。TurboS 报 77.9，复算 78.69，排名不变。 仅复核公开材料，不推断作者意图。

PDF SHA-256：`fb87897be68f9f4bda9a6138a5f25bdfe1255e5f7e0626c03638533428d5ced5`

[复核方法](../../../../checks/tencent/round6/README.md) · [复算脚本](../../../../checks/tencent/round6/verify.py) · [运行输出](../../../../checks/tencent/round6/results.txt)
