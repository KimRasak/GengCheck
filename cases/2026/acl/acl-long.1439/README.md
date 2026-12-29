# RubricBench: Aligning Model-Generated Rubrics with Human Standards

`GC-2026-ACL-acl-long.1439` · 待澄清 · [出版方](https://aclanthology.org/2026.acl-long.1439/) · 表 2、4、附录 B.2

[ACL 2026 会议版](https://aclanthology.org/2026.acl-long.1439.pdf) 首页署名 Tencent Hunyuan。[第三方已提出字段重复](https://github.com/planepig/rubricbench/issues/1)。独立复核[固定版本](https://github.com/planepig/rubricbench/tree/07daecc72ac159b63b0e15b209bdc5055c7c186e/samples)，按 case_id 对齐，四份 JSON 与四份 CSV 均覆盖同一批 1,147 个唯一 ID。

- Auto-Rubric、RocketEval、CheckEval 的 `rubric_revision` 三者逐题相同 1,147/1,147，但 `rubric_judgment` 三者同时相同为 0；Auto-Rubric 对 OpenRubric 的 revision 相同为 0。不是整份评判结果复制。
- [表 4](https://aclanthology.org/2026.acl-long.1439.pdf#page=8) 前三种方法平均条数分别为 13.2、4.4、14.6。按[附录 B.2](https://aclanthology.org/2026.acl-long.1439.pdf#page=14)的非空行规则直接数该字段，三者均为 22.6966。原字段含 Markdown 标题，不能假定就是论文最终传入匹配器的条目。需确认真实字段、模型版本、抽样及预处理。
- 用公开标签按缺失计错，重算 Gemini-3-Flash 样例。Auto、Rocket、Open 依次为 650、648、665 / 1,147，即 56.7%、56.5%、58.0%；与[仓库样例榜](https://github.com/planepig/rubricbench/blob/07daecc72ac159b63b0e15b209bdc5055c7c186e/README.md#L90-L95)一致；[论文表 2](https://aclanthology.org/2026.acl-long.1439.pdf#page=6)对应行为 56.8%、56.6%、58.1%。样例并不保证与论文同批次，未见名次反转。


[复现步骤与固定版本](../../../../checks/tencent/round3/README.md) · [复核脚本](../../../../checks/tencent/round3/verify.py) · [运行输出](../../../../checks/tencent/round3/results.txt)

## 版本与更新

2026-12-30 登记第三轮复核。待核实论文实际实验口径；不据此推断作者意图。

会议版 PDF SHA-256：`4ad2d75b6dfa2b5b69786609a33d4b409fc08ce165cdf8dd031614f55df296e8`
