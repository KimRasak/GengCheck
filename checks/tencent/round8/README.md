# 第八轮：模型微调时会抽到哪些测试输入？

2026-12-30。两篇均在第六轮计过数。**重放的是公开代码的采样索引，不是论文权重的实际训练日志。** 文生图提示是输入，不是参考图、偏好标签或答案。下列结果不能证明模型记忆、成绩虚增或作者意图。

## MixGRPO：重放后 16/400，不是 157/400

[论文 v7](https://arxiv.org/pdf/2507.21802v7) §4.1、附录 11 的 FLUX.1-dev 配置是 32 卡、每卡 1 条、最多 300 轮，文中写明用 9,600 条，测试 400 条。[仓库说明](https://github.com/Tencent-Hunyuan/MixGRPO/blob/19946facaefa33eca1b565ec87c6fc7cca14e339/README.md#L117-L137)指定了训练和测试文件。README 写的是 FastGRPO 脚本名，本次按实际存在的 [MixGRPO 脚本](https://github.com/Tencent-Hunyuan/MixGRPO/blob/19946facaefa33eca1b565ec87c6fc7cca14e339/scripts/finetune/finetune_flux_grpo_MixGRPO.sh)重建，不假定就是当时的启动命令。

1. [HPDv2](https://huggingface.co/datasets/ymhao/HPDv2/tree/bb0f2563e451e11c3f376b2ba93615db00e042e1) 的 train.json 有 103,700 个不同提示，与 test.json 的 400 个不同提示精确相交 157 个。MixGRPO 的原始交集与之集合相等，**上游已有交叉**。不要把这里的 400 条和 SRPO 的 3,200 条混为一谈。
2. [推理端](https://github.com/Tencent-Hunyuan/MixGRPO/blob/19946facaefa33eca1b565ec87c6fc7cca14e339/fastvideo/sample/sample_flux.py#L403-L412)去掉首尾空白后，测试第 357 行也命中，合计 158 条。[预处理](https://github.com/Tencent-Hunyuan/MixGRPO/blob/19946facaefa33eca1b565ec87c6fc7cca14e339/fastvideo/data_preprocess/preprocess_flux_embedding.py#L33-L138)过滤汉字、截取前 50,000 行后剩 85 条交叉。按 [8 卡](https://github.com/Tencent-Hunyuan/MixGRPO/blob/19946facaefa33eca1b565ec87c6fc7cca14e339/scripts/preprocess/preprocess_flux_rl_embeddings.sh)默认种子 0 打乱，按 rank 拼接。
3. [训练端](https://github.com/Tencent-Hunyuan/MixGRPO/blob/19946facaefa33eca1b565ec87c6fc7cca14e339/fastvideo/train_grpo_flux.py#L843-L855)按 sampler_seed=7144 再打乱，首轮 epoch=0。前 300 步抽到 **16 个不同测试提示（4%）**，首次为第 24 步 rank 7，训练第 32130 行等于测试第 63 行。第 300 步在取数前保存，最后命中在第 280 步，计数不变。只改预处理为 4、2、1 卡，分别为 15、21、12 条。并行采样和两次 randperm 独立重建的 9,600 个行号一致。[逐条行号](mix.csv)

## SRPO：按保存点区分训练和可视化

[论文 v3](https://arxiv.org/pdf/2509.06942v3) §4 的自动评测使用 3,200 条，人评为[四类各前 125 条](https://huggingface.co/datasets/zhwang/HPDv2/tree/b9517430f34b1080d4f741118d2a440155a165cd/benchmark)。[说明](https://github.com/Tencent-Hunyuan/SRPO/blob/e3138711bf99fb0261660fd6e7a84d0f43a561b8/README.md#L169-L182)允许自定义数据，要求另复制 videos2caption2.json。本次只检查仓库自带版本；1,748 条 caption 与相应预处理编号逐条一致，其中 14 条与自动评测重合，4 条属于人评子集。

[HPS 启动脚本](https://github.com/Tencent-Hunyuan/SRPO/blob/e3138711bf99fb0261660fd6e7a84d0f43a561b8/scripts/finetune/SRPO_training_hpsv2.sh)每卡 1 条。[训练入口](https://github.com/Tencent-Hunyuan/SRPO/blob/e3138711bf99fb0261660fd6e7a84d0f43a561b8/fastvideo/SRPO.py#L795-L883)不打乱，第 20 步开始前保存，随后切换可视化。按论文 32 卡、无断点续训，前 19 步 608 条中有 **6 条与自动评测重合，其中 2 条也在人评中**（photo 第 113、86 条）。不把保存后的命中计入。[逐条行号](srpo.csv)

## 复现与局限

空目录下运行 `python3 /绝对路径/replay.py`（Python 3.13、torch 2.14.0 CPU、curl，不使用 `-O`），保留脚本旁的 [hashes.txt](hashes.txt)。自动获取固定版公开文件，核验摘要；对照 [results.txt](results.txt) 和两份 CSV。行号和步数从 1 开始，rank 从 0 开始。没有下载模型或执行外部训练代码。要判断实际影响需原始 prompt 清单、采样日志和逐题得分；各模型应在相同的去重子集上重算，并与全量排名比较。

## 随机数筛查：首段命中未通过后段验证

本地 66 份 PDF（含不同版本和对照材料，并非 66 篇新论文），用仓库 `extract.py`、`match.py` 筛出 140 条路径；32 对相似路径来自同篇不同版本。排除 `ocr2`、`planning1` 重复版本后，106 条至少 40 点的路径进入扩展扫描。对前 40 点二阶差分，比较 NumPy RandomState/default_rng、标准正态/均匀、种子 0–9999、偏移 0–500。最强候选为 PlanningBench 第 11 页第 5 号路径（从 0 开始），RandomState(5555) 正态、偏移 69。首段相关 −0.912，剩余 135 点仅 0.067，全段 −0.225。**不能复现整条曲线**。这不是显著性检验；不覆盖光栅图、压缩路径还原或其他随机过程。

在仅含提取结果 JSON 的目录中，把仓库根目录加入 `PYTHONPATH` 后运行 [noise.py](noise.py)。本地文件名与摘要见 [pdf-hashes.txt](pdf-hashes.txt)，[输出](noise.txt)。
