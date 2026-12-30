# CL-bench Life: Can Language Models Learn from Real-Life Context?

`GC-2026-arXiv-2604.27043` · 待澄清 · [arXiv v1](https://arxiv.org/abs/2604.27043v1) · 表 2、3

[论文 v1](https://arxiv.org/pdf/2604.27043v1)（Hunyuan Team, Tencent 与复旦，PDF SHA-256 `4089eb2eab7c5ca6405eea67c6a84099dd6daa25dd7acc8b88b79bc5b7bfbd52`）与[项目仓库 PDF](https://github.com/Tencent-Hunyuan/CL-bench/blob/f7764d281614a052a35255fb0f2abe8d636d5b3c/clbench-life-paper.pdf)文件一致。[表 1](https://arxiv.org/pdf/2604.27043v1#page=4)及第 5 页说明三大类各 135 题，子类均衡。实读[数据版本](https://huggingface.co/datasets/tencent/CL-bench-Life/tree/cd2589fab8ed0af47b2c96b4e104478d72560ebe)有 405 个不同 task_id，九个子类各 45 题，共 5,348 条评分标准。[表 2 与 §4](https://arxiv.org/pdf/2604.27043v1#page=8)称每个模型进行三轮独立试验，每题全满足才计成功。核查日[官网榜单数据](https://www.clbench.com/data/life-data.json)的 Hy3 preview (High) 四组均值与标准差同表 2。

**检验前提**：三个完整轮次，每题 0/1，等权汇总，最后按展示精度就近舍入。所有模型使用同一规则。表 3 本身没有另写重复次数，以下把它作为同一批实验的细分结果进行交叉核对。

- [表 3](https://arxiv.org/pdf/2604.27043v1#page=9) 有 90 个子类率，其他九个模型 81 项全都与分母 135 相容。Hy3 的第 1、3、6、7、8 列不相容，依次为 14.4%、14.4%、14.4%、23.3%、12.2%。例如 19/135 和 20/135 分别显示 14.1% 和 14.8%，没有整数落在 14.4% 的舍入区间内。
- 单独检查表 2：Hy3 在第二大类为 **15.9 ± 1.6%**。三轮各 135 题，15.9% 要求总成功数位于 `[64.1925,64.5975]`，没有整数；换总体标准差也无济于事。其他两大类均值和标准差在样本标准差口径下也无法同时成立。总体 15.7 ± 0.9% 单独看可行。
- 联合检查：从子类反推成功数，汇总到大类，枚举每个大类各轮的整数成功数与轮次排列，检查能否同时满足大类和总体均值、标准差。其他九行在三轮样本标准差下均有解，Hy3 无解。两轮完整计分时只有 Hy3 有解。

**两种反例，均为合成数据**：① 两轮完整计分，每轮三大类分别为 `(21,23,17)` 和 `(25,20,21)`，即 61/405、66/405；② 三轮有缺评，按各轮有效题数分别计算再取平均，总体分别为 63/402、59/401、66/398。两组构造均通过表 2 四个均值、四个样本标准差和表 3 九个子类率的全部检查。具体分配见 [verify.py](../../../../checks/tencent/round5/verify.py) 的 `witness` 调用。构造只证明非唯一性，不是估计真实发生概率。

**缺评路径有代码依据**：[公开计分器](https://github.com/Tencent-Hunyuan/CL-bench/blob/f7764d281614a052a35255fb0f2abe8d636d5b3c/eval.py#L331-L390)对评审失败只增加错误计数，不写入计分文件。此问题已有[第三方 Issue 30](https://github.com/Tencent-Hunyuan/CL-bench/issues/30)。用两条合成输入、单线程、一次尝试，离线替换评审调用：第一条始终正确，第二条若判错或待测模型无输出，均为 1/2；若第二条评审调用失败，则为 1/1。此行为不能证明论文恰好缺评 14 次。需每轮各子类成功、失败、有效计分数，缺评重试和标准差定义，以及是否另用实验版本。

## 复核与更新

2026-12-30 登记。仅核对指定版本，未取得原始实验日志，不推断作者意图。

[转录数据](../../../../checks/tencent/round5/life.csv) · [复算脚本](../../../../checks/tencent/round5/verify.py) · [第五轮复核说明](../../../../checks/tencent/round5/README.md)
