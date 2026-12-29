# SnapBench: Benchmarking Snap-and-Ask Multimodal Retrieval for Mobile Interactions

`GC-2026-Findings-EMNLP-findings-emnlp.955` · 待澄清 · [出版方](https://aclanthology.org/2026.findings-emnlp.955/) · 附录 B.1.2、Recall@1

[Findings EMNLP 2026 论文](https://aclanthology.org/2026.findings-emnlp.955.pdf#page=16)首页：Tencent Yuanbao 与 ARC Lab, Tencent。附录 B.1.2 说明按图片感知哈希和规范化图注组合去重。核验的是[作者公开仓库固定版本](https://github.com/zrchen03/SnapBench/tree/3ac2cc1d344dbdb316006a425e8c640c315ff3a0)，不是私有采集库。

- 读完 1,145 条查询。按官方[加载器](https://github.com/zrchen03/SnapBench/blob/3ac2cc1d344dbdb316006a425e8c640c315ff3a0/snapbench/data.py#L103-L137)的文件名和原始图注得到 9,085 项；换成 Git LFS 指针文件的 Git 对象标识和原始图注只剩 8,898 项。相差 187 项，不是 187 道错题。按指针比对，查询图和图库间没有完全相同的文件。
- 在同一查询内交叉比较 `gt` 和 `hard_negative`，以指针相同且图注逐字符相同筛选。对命中的 23 个文件下载真实媒体，逐字节复核：**10 个查询、13 对正负例完全相同**。完整 ID 和 SHA-256 见 [pairs.csv](../../../../checks/tencent/round4/pairs.csv)。这 10 个查询约占 0.87%，不代表榜单误差为 0.87 个百分点。
- 例 `bench_0262`：正例 `06223.webp`、负例 `04994.webp`，图注均为 `A Cute Teddy Dog`，文件 SHA-256 均为 `5ebe933c01715cc0fbd005eba544182ff6b0136f5844f7f8384af09b9a9a0cee`。
- [官方指标](https://github.com/zrchen03/SnapBench/blob/3ac2cc1d344dbdb316006a425e8c640c315ff3a0/snapbench/metrics.py#L15-L49)采用稳定排序。逐对设这两项同得最高分 1，其他项为 0，仅交换这两个同分项所在列的 ID。13 次对照的 Recall@1 均在 0、1 之间翻转。这是**合成打分矩阵**，没有声称真实模型一定把它们排在第一。
- 下一步：需原论文逐题检索分数与图库版本。合并同内容条目、统一相关性标注后，与原始榜单及各扰动条件的差值做对照。数据发布时替换图片也可能造成重复。

## 复核与更新

[复现步骤](../../../../checks/tencent/round4/README.md) · [脚本](../../../../checks/tencent/round4/verify.py) · [运行结果](../../../../checks/tencent/round4/results.txt)

2026-12-30 登记。以上为公开版本的核查结果，未核实原始实验日志，不推断作者意图。

会议版 PDF SHA-256：`445bb121989ce482ddc79c8f803450ffa8c4b60dcaeeb5adc4181d9d6b9d635d`
