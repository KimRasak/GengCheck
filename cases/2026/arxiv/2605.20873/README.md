# PlanningBench: Generating Scalable and Verifiable Planning Data for Evaluating and Training Large Language Models

`GC-2026-arXiv-2605.20873` · 待澄清 · [arXiv v2](https://arxiv.org/abs/2605.20873v2) · 表 2、3

[论文 v2 表 2、§4.1.1](https://arxiv.org/pdf/2605.20873v2#page=7)（混元与高校合作；PDF SHA-256 `4993b6e0cb30f036523d2918be27bbfdaa35c7a6b461c3b31a781b5b423278cd`）。[发布数据](https://github.com/Tencent-Hunyuan/PlanningBench/tree/a7970a854526f458368be105be5e35d804b12fe3/data)有 467 个唯一 idx 和 467 个不同消息输入。只查 All-pass，不把 Avg-pass 当二元率。文中定义单条回答是否满足全部要求，未明确逐模型重复次数和聚合方式。

- 若每题一次等权二元计分，表 2 的 18 行有 14 行不符合 467 分母。单凭这一点不能排除多轮平均或不同分母。
- [表 3](https://arxiv.org/pdf/2605.20873v2#page=9)与 §4.1.4 表明错误分析排除通过及空白等案例，每个剩余案例只归入一个主要错误类别。枚举语义错误总数 1–467，五项必须能各自还原为整数且合计恰为该总数。然后允许每个模型的 All-pass 分母各自取 1–467 任意整数，要求语义失败数不超过该轮全部失败数。**两表共有的 11 行中 8 行仍无解**。这里只排除同批、每题一条、按案例等权的协议。
- GPT-5.4-xhigh：63.17% 只能是 295/467，至多 172 个失败。五项占比 15.1、65.5、11.3、3.4、4.6 最小可行计数为 36、156、27、8、11，共 238。Seed-2.0-pro-high：44.33% 对应 207/467，至多 260 个失败，表 3 至少需 413 个。Hy3-Preview 在放宽有效分母后有解，不列入 8 行。
- [作者仓库回复](https://github.com/Tencent-Hunyuan/PlanningBench/issues/1#issuecomment-4643043446)说明未公开完整评测脚本。需确认是否按任务类别宏平均、是否合并多批回答、是否重跑错误分析，并索取逐模型通过/失败/排除及五类整数计数。不能把该条件性矛盾直接解释成新增或伪造失败案例。

## 复核与更新

2026-12-30 登记。仅核对指定版本，未取得原始实验日志，不推断作者意图。

[转录数据](../../../../checks/tencent/round5/planning.csv) · [复算脚本](../../../../checks/tencent/round5/verify.py) · [第五轮复核说明](../../../../checks/tencent/round5/README.md)
