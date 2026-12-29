# Stream3D-VLM：作者确认发布的 4B 模型训练混入测试数据

核对日期：2026-12-29。**可以确认测试泄漏，不能确认故意造假。** 计为一篇署名混元的公开预印本，不计作已正式发表的 ECCV 论文。

## 可直接核验的证据

1. [论文 v1 首页](https://arxiv.org/pdf/2606.06891v1#page=1)列单位 2 为 Tencent Hunyuan。[第 6 页](https://arxiv.org/pdf/2606.06891v1#page=6)描述数据生成使用三个来源的训练划分；[第 7 页 §3.4](https://arxiv.org/pdf/2606.06891v1#page=7)称评测来自相应验证划分。这是设计描述，不是实际训练清单。
2. [12 月 24 日仓库维护者回复](https://github.com/hanxunyu/Stream3D-VLM/issues/10#issuecomment-8019982968)将发布的 4B 权重与论文表 2、3 的评测联系起来。[表 2](https://arxiv.org/pdf/2606.06891v1#page=11)单列 Forward Response；4B 行的 NA、MCA、OEA 分别是 55.3、60.6、41.9。这是论文值，不是复现实验结果。
3. [12 月 28 日仓库所有者明确回复](https://github.com/hanxunyu/Stream3D-VLM/issues/11#issuecomment-8142784466)：复查原始训练设置后，确认发布的 4B 权重训练时误纳入了 Stream3D-Bench 的 Forward 子集，并表示决定从 ECCV 撤稿。[同日项目公告（固定提交）](https://github.com/hanxunyu/Stream3D-VLM/blob/8c8abb4e5b76fbb571ec558532e04a8057dc0fa7/README.md#L1-L4)再次确认泄漏。两处均为作者方陈述，并非两个独立调查结论。

## 影响与未决问题

- 发布的 4B 权重在该子集上的表现不能作为未见样本泛化能力的独立证据。涉及该子集的综合得分也需用干净划分重做；不能据此推断其他子集、所有权重或其他论文均受污染。
- [Issue #11](https://github.com/hanxunyu/Stream3D-VLM/issues/11) 的高命中率和移动时间区间实验由第三方报告，使用了改动后的推理设置；不能直接与论文表 2 的指标相减。此次访问其指定的基准数据版本返回 HTTP 401，未独立重跑或核算训练样本重叠率。
- 作者解释为误混，另称推理实现问题使异常未被及早发现。要确认影响范围，需对应表 2 的权重标识、实际训练清单及数据划分记录。要判断是否明知并隐瞒，还需能证明知情时间与行为的证据。作者宣布决定撤稿不等同于会议已完成撤稿或认定学术不端。

## 版本记录

本次下载的 [arXiv PDF](https://arxiv.org/pdf/2606.06891) 首页标注 v1（2026-06-05），SHA-256 为 `c12b81231162bd4180bf572b63fe9a2a810e8eed9a02d53147842181ba025f37`。固定提交的 [README 原文](https://raw.githubusercontent.com/hanxunyu/Stream3D-VLM/8c8abb4e5b76fbb571ec558532e04a8057dc0fa7/README.md) SHA-256 为 `dea6d35493d4f6e7832ba650e1d944fffe8ddb59682a31c827a71c5c1effda65`。指纹仅用于核对文件版本。
