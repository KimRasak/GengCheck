# MixGRPO: Unlocking Flow-based GRPO Efficiency with Mixed ODE-SDE

`GC-2025-arXiv-2507.21802` · 待澄清 · [arXiv v7](https://arxiv.org/abs/2507.21802v7) · 表 1、正文第 10 页

[v7 表 1](https://arxiv.org/pdf/2507.21802v7#page=9)的 MixGRPO 是 149.326 秒/迭代，[第 10 页正文](https://arxiv.org/pdf/2507.21802v7#page=10)为 150.839 秒，后者与 [v1 第 7 页](https://arxiv.org/pdf/2507.21802v1#page=7)相同。相对 DanceGRPO 的 291.284 秒，分别节约 48.74%、48.22%，都接近文中的约 50%。最快冻结变体 83.278 秒对应节约 71.41%，支持 71% 的主张。不过该变体的 Pick Score 0.232 低于官方设置的 0.233，不能笼统称两个 Flash 变体所有指标都更高。

## 复核与更新

2026-12-30 登记。v7 表 1 每轮耗时 149.326 秒，正文为 150.839 秒，与 v1 表格相同。 仅复核公开材料，不推断作者意图。

PDF SHA-256：`91e85ca0c6b11039735db7a7673f8d608f373e36a8e8adc3f9aa4dc994301f42`

[复核方法](../../../../checks/tencent/round6/README.md) · [复算脚本](../../../../checks/tencent/round6/verify.py) · [运行输出](../../../../checks/tencent/round6/results.txt)
