# Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference

`GC-2025-arXiv-2509.06942` · 待澄清 · [arXiv v3](https://arxiv.org/abs/2509.06942v3) · §4.2、图 4

[Directly Aligning the Full Diffusion Trajectory with Fine-Grained Human Preference，v3 §4.2](https://arxiv.org/pdf/2509.06942v3#page=5)、[图 4](https://arxiv.org/pdf/2509.06942v3#page=6)。论文写明 500 个提示词、每个提示词 5 位不同评审，采用四档评级，并提及专家校准和处理分歧。**若每种方法、每个维度每人每题贡献一票，全部等权且无缺评**，优秀率只能按 100/2500 = 0.04 个百分点递增。

- 从 PDF 矢量文本定位 30 根柱子的下、上两组百分比，排除 6 个轴标签，按显示精度各放宽半个末位单位。三版图中文字相同，不重复计数。下边界 Excellent 的 30 项中 14 项无解；另 30 个上边界标签，若表示优秀和良好累计占比，20 项无解。两组来自同一图，不视作独立证据。
- 例如 SRPO 美学优秀率 40.47%，相邻整数票为 1,011/2,500=40.44%、1,012/2,500=40.48%。细节维度 39.47% 也无解。问题同时出现在基线。30 个优秀率都能由 1,500 票产生，但这个分母仍不能解释 6 个上边界数字，不能据此认定每题只有三人评价。
- 需确认每个提示词生成几张图、各维度实际有效票数、专家仲裁和加权规则。表 1 的现实感主结果 8.2% 与 38.9% 都能由 2,500 票舍入得到，不能用其他标签反推这两个结果虚假。[转录](../../../../checks/tencent/round6/srpo.csv)

## 训练提示交叉（2026-12-30）

按公开 HPS 配置、仓库自带清单与论文 32 卡重放，第 20 步保存前的 608 条提示中，有 6 条与自动评测重合，其中 2 条属于人评子集。 交叉的是输入而非参考图或答案；无原始训练日志，不能推断论文权重实际接触、记忆或分数变化。[第八轮采样重放与逐条证据](../../../../checks/tencent/round8/README.md)

## 复核与更新

2026-12-30 登记。按每题 5 人、共 2,500 票等权计，图 4 有 14/30 个优秀率无法还原为整数票数。 仅复核公开材料，不推断作者意图。

PDF SHA-256：`6f3c8faa402abc2fc9f3ed16db6538518ec1f262cb291b9fa790cf7fec91c22a`

[复核方法](../../../../checks/tencent/round6/README.md) · [复算脚本](../../../../checks/tencent/round6/verify.py) · [运行输出](../../../../checks/tencent/round6/results.txt)
