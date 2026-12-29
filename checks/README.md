# Tencent AI Lab 署名论文抽查

按 ACL Anthology 会议版首页至少一位作者署名 Tencent AI Lab 选取，不核验当前雇佣关系。以下为非随机抽样，仅核对列出的表格，未重跑实验。

## 正文与表格不一致

[长文本翻译论文，第 7180 页](https://aclanthology.org/2024.findings-acl.428.pdf#page=6) 的[复算数据](2024.findings-acl.428.csv)中，十个分项来自表 3，`reported` 来自 §4.2 正文，而非表中 Avg. 列。分项保留一位小数，正文保留两位，按四舍五入取容差 `0.05 + 0.005 = 0.055`。

```sh
# 从仓库根目录运行
python3 gengcheck.py means checks/2024.findings-acl.428.csv --tol 0.055
```

| 系统 | 表 3 Avg. | 分项等权均值 | §4.2 正文 |
| --- | ---: | ---: | ---: |
| Tencent | 30.3 | 30.29 | 30.48 |
| GPT-3.5 | 30.5 | 30.48 | 30.29 |
| GPT-4（对照） | 31.4 | 31.36 | 31.36 |

三行复算结果取一位小数均与表格相符。前两行与正文各差 0.19，不能仅用显示精度解释；正文称两者表现接近，这一点不受影响。

## 其余抽查项未发现超出舍入容差的差异

- [Going Beyond Sentence Embeddings](https://aclanthology.org/2023.acl-short.49.pdf)：表 1，七组斜杠后减斜杠前的差值取均值，与 Avg. gain 比较，容差 0.15。
- [On the Dimensionality of Sentence Embeddings](https://aclanthology.org/2023.findings-emnlp.694.pdf)：表 3、4，七项等权均值，容差 0.01。
- [DistillCSE](https://aclanthology.org/2023.findings-emnlp.547.pdf)：表 3–5，七项 STS 等权均值，容差 0.01。
- [Tencent’s Multilingual Machine Translation System for WMT22](https://aclanthology.org/2022.wmt-1.102.pdf)：表 3、4，按翻译方向数 22、22、4、4、48 加权复算 BLEU 和 ChrF++ 的 ALL 列，容差 0.01。
