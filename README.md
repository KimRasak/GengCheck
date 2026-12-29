# GengCheck｜耿同学查论文

开源论文核查工具：复算表格均值、检查指标一致性、比对 PDF 实验曲线。非官方项目。

[论文复核记录](cases/README.md) · [数据索引](cases/index.csv) · [使用指南](USAGE.md) · [提交与更正](cases/TEMPLATE.md)

## 快速试用

```sh
python3 gengcheck.py means examples/means.csv
python3 gengcheck.py metrics examples/metrics.csv
```

## 下一批 TODO

- [ ] **腾讯 AI**：整理混元、腾讯 AI Lab 等团队研究人员公开发表的论文。
- [ ] **字节跳动 Seed**：整理 Seed 研究人员公开发表的论文，覆盖跨机构合作。
- [ ] **顶会**：按届抽样复核 NeurIPS、ICML、ICLR、ACL、EMNLP、CVPR 主会论文。
- [ ] **统一复核**：合并去重，按相同规则筛查，公布样本量、有效覆盖率和可复算案例。

机构归属以论文发表时的公开署名为准。选样不代表存在疑点，筛查结果不等于学术不端认定。
