# E.T. Bench: Towards Open-Ended Event-Level Video-Language Understanding

`GC-2024-NeurIPS-38ace89a980ead30c6be2b46afc1a5bd` · 待澄清 · [NeurIPS 2024 会议版](https://proceedings.neurips.cc/paper_files/paper/2024/file/38ace89a980ead30c6be2b46afc1a5bd-Paper-Datasets_and_Benchmarks_Track.pdf) · 表 3、附录 A.2、C.2、D.1

## 训练和测试视频是否独立？

附录 C.2 描述了避免视频重叠的采样方式。公开第三阶段微调清单（163,880 条）与测试清单（7,289 条）没有相同的完整路径，但跨目录有 42 个相同文件名。再去掉 ActivityNet 11 位 ID 前的 `v_`，共找到 **44 个共同源 ID、49 对记录**，时长差均不超过 0.334 秒。[逐对核对](../../../../checks/tencent/round7/crosswalk.csv)

例如 `3xtajSoImSc` 的两条记录都描述烹制肝脏，训练区间 28–36 秒，测试区间 27.337–33.318 秒。要确认训练泄漏，仍需匹配视频帧并核对实际训练加载记录。清单交叉不能证明模型见过测试答案。

## 不看视频能否得分？

以下两项均用 ECA 文本时间戳版 500 题，**不涉及上述重叠 ID**。

- [仅看四个时间区间](../../../../checks/tencent/round7/blind.csv)：优先选从零秒开始的项，否则选时长最接近四项平均值的项，平手选靠前者。严格按字母答对 **311/500（62.2%）**。规则是在查看数据后设计的，不能当作独立测试成绩。
- [全错对照](../../../../checks/tencent/round7/scores.txt)：按标准答案循环后移一个字母，严格计分为 0，公开脚本判对 **49/500（9.8%）**。脚本在解析出错误字母后仍尝试语义匹配。需用原始模型输出和当时的评分版本重算，才能判断对表 3 的影响。

## 版本与更新

2026-12-30 登记。[第七轮报告、固定版本、复现环境与命令](../../../../checks/tencent/round7/README.md) · [清单与选项脚本](../../../../checks/tencent/round7/et_audit.py) · [评分对照](../../../../checks/tencent/round7/scorer.py)

会议版 PDF SHA-256：`1b00906f48d42c7d8fa89949ff277020921edaa8eec4c8bb1233e2a4a7dc0e3c`
