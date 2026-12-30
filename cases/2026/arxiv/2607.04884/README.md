# HunyuanOCR-1.5: Making Lightweight OCR VLMs Faster and Better

`GC-2026-arXiv-2607.04884` · 已解释 · [arXiv v3](https://arxiv.org/abs/2607.04884v3) · §7.1、公式 12、表 3

[v3 §7.1 公式 12、表 3](https://arxiv.org/pdf/2607.04884v3#page=13)：同一批 N 张，若平均时延为 Σt/N、页吞吐为 N/Σt，则乘积应为 1。分别考虑三位小数精度，表 3 七行有六行不相容；表 4、5 共 32 对都能满足。**反证**：[官方计时程序](https://github.com/Tencent-Hunyuan/HunyuanOCR/blob/1ef4179e53cf860f7e6fd8276a292e5d05b3e927/docs/benchmark.md#L66-L95)中页吞吐用整轮 wall time 而非各请求耗时之和。按[公开总时间](https://github.com/Tencent-Hunyuan/HunyuanOCR/blob/1ef4179e53cf860f7e6fd8276a292e5d05b3e927/docs/benchmark.md#L14-L23)得 930/1316.5≈0.706 页/秒、2821.9/1316.5≈2.14 倍。建议澄清公式适用范围，不判为加速造假。[转录](../../../../checks/tencent/round6/ocr.csv)

## 复核与更新

2026-12-30 登记。按整轮耗时计算吞吐量，可以复算 2.14 倍加速。 仅复核公开材料，不推断作者意图。

PDF SHA-256：`648ba57d99b740851cdb0bb2b29a0ec8bd8e1b3428a5a536388cf7595fc49f4a`

[复核方法](../../../../checks/tencent/round6/README.md) · [复算脚本](../../../../checks/tencent/round6/verify.py) · [运行输出](../../../../checks/tencent/round6/results.txt)
