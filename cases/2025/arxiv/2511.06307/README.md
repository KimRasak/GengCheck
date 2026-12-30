# DRIVE: Data Curation Best Practices for Reinforcement Learning wIth VErifiable Reward in Competitive Code Generation

`GC-2025-arXiv-2511.06307` · 待澄清 · [arXiv v1](https://arxiv.org/abs/2511.06307v1) · §4.2、表 2

[DRIVE v1 表 2、§4.2](https://arxiv.org/pdf/2511.06307v1#page=5)和[作者仓库结果](https://github.com/Tencent-Hunyuan/DRIVE-RLVR/blob/047d87b2582a67d7cb25cf147c835bd4b6b2aa4e/README.md#L77-L88)。对同一 32k 设置逐列做 RL 减 SFT，绝对增益容差 0.001（两数各保留三位）。

| LiveCode | SFT → RL | 复算增益 | 相对增益 |
|---|---|---:|---:|
| 08–11 | 0.602 → 0.699 | +0.097 | +16.1% |
| V5 | 0.594 → 0.697 | +0.103 | +17.3% |
| V6 | 0.549 → 0.703 | +0.154 | +28.1% |

正文将 08–11 和 V6 的绝对增益写为 0.077、0.103，将 V6 相对增益写为 17.3%。后两数对应 V5，表 2 相对提升行与复算一致。Codeforces 对 Nemotron 的提升应为 0.182−0.132=0.050，而非正文 0.056。对自家 SFT 的 +58.3% 则可复算。§4.1 已披露第二阶段使用 LiveCodeV6，且 §4.4 再次指出该集受污染，不能把 V6 当成未见数据上的泛化，也不是新发现的隐瞒泄漏。[转录](../../../../checks/tencent/round6/drive.csv)

## 复核与更新

2026-12-30 登记。正文称 LiveCode V6 相对提升 17.3%，表 2 复算为 28.1%；17.3% 对应 V5。 仅复核公开材料，不推断作者意图。

PDF SHA-256：`fdd310166b9723492e1b1d5d82ef4d3a6b4fcaa10b8259a0cb918c6a1b2912c1`

[复核方法](../../../../checks/tencent/round6/README.md) · [复算脚本](../../../../checks/tencent/round6/verify.py) · [运行输出](../../../../checks/tencent/round6/results.txt)
