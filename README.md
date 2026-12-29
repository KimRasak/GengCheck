# GengCheck｜耿同学查论文

**论文说提升了，数字对得上吗？**

GengCheck 是一个开源论文核查工具箱。灵感来自「耿同学」的学术打假思路，独立开发，非本人或团队官方项目。我们公开复算方法，不用异常分数给作者定性。

*Reproducible checks for research tables, metric consistency and experimental figures.*

| 要核查的问题 | 现在能做什么 | 输入 |
| --- | --- | --- |
| 表格里的平均分算对了吗？ | 按等权均值复算，列出超过容差的行 | [分项与报告值](examples/means.csv) |
| 两个指标能同时成立吗？ | 检查当前占比是否超过历史累计占比、累计占比是否下降 | [按时间排列的比例](examples/metrics.csv) |
| 不同实验的曲线是否共享波动？ | 提取 PDF 矢量路径，匹配二阶差分、拟合缩放和平移，并初筛常见随机序列 | PDF |

## [论文复核记录 →](cases/README.md)

按年份和会议浏览可复算的图表问题，或在 [CSV 索引](cases/index.csv) 中按核查项和状态检索。记录包含适用前提、复算方法和更正历史，不是学术不端认定。

## 先试两份合成数据

表格和指标模块只需 Python 3.10+ 标准库。先按示例整理 CSV，工具不会自动猜测论文中的列含义。

```sh
python3 gengcheck.py means examples/means.csv
python3 gengcheck.py metrics examples/metrics.csv
```

第一条命令会指出第二行报告的 `81.77` 与复算均值 `80.7667…` 不一致。第二条会指出第 2 轮当前占比超过累计占比、第 3 轮累计占比下降。结果以 JSON 输出，可用 `--tol` 设置绝对容差。

- **均值**：默认容差 `0.01`，适用于分项和平均分都保留两位小数的常见情况。加权平均、不同样本量或只汇总部分列时，先确认口径。
- **指标**：每个 CSV 只放一组按时间排序的实验。比例范围 `[0,1]`，默认容差 `0.001`。要求总体固定、时点对齐、累计包含当前；滚动窗口不适用。
- **复核**：先回看图注、单位、原始数据和勘误。命中只说明需要解释，不是学术不端结论。请勿在公开 Issue 中上传未公开论文或未经核实的指控。

## 后续方向（尚未实现）

- 跨论文核对基线分数，标明数据集版本与评测协议差异。
- 复算正文中的提升幅度，检查是否改变方法排名。
- 检查引用来源是否支持文中的具体陈述。

## 实验曲线检测 · PDF curve screening

An exploratory screen for shared shapes in research figures, not a test for fabrication. Work in a separate, private data directory. Use trusted or sandboxed inputs. Review the proceedings host's terms before batch access. Selected reproducible observations are documented separately in the [case registry](cases/README.md); raw screening hits are not published.

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m unittest -v
repo=$PWD
mkdir -p ../local-data && cd ../local-data
curl -fsSL https://proceedings.mlr.press/v267/ -o index
python "$repo/collect.py" 10  # small pilot; accepts a target count
python "$repo/extract.py"
python "$repo/match.py"
```

Alternatively skip collection and put local PDFs in an empty data directory. Requires curl for collection. Use a fresh directory for every corpus; extraction caches JSON by stem. Check successful file counts before interpreting coverage. Selection uses title terms and stable priority order in collect.py, not random sampling.

- Extraction: stroked contiguous line paths, monotone x, at least 20 vertices. Raster figures, many curves encoded as Beziers and short series are missed. Multiple paths may represent one series. Vertices are not necessarily measurements.
- `pairs.tsv` (no header): file stem, zero-based path index, one-based page for each path, vertex count, signed cosine of second differences, slope and max absolute error in PDF points for the affine y fit (first to second). Grouped by vertex count; absolute cosine above 0.995. This does not align the x axes. Smooth curves, shared controls, redraws and clipping can generate large numbers of false matches. Pair enumeration is quadratic per length.
- `noise.tsv`: stem, path index, page, absolute cosine, seed, generator, distribution, offset. Compares the first 40 vertices to a small fixed NumPy reference bank (20 seeds, 2 generators, 2 distributions, offsets 0–500). Threshold 0.90. No multiple-testing calibration. Never interpret a hit without an independent full-series fit and controls.
- For follow-up, independently recover axis ticks and units, check captions and methods, compare against original data and ask authors about plausible explanations. No score infers intent.

## Pilot (ICML 2025)

On a 500-PDF title-filtered sample, 24,745 paths from 229 papers passed extraction; 22,282 survived the roughness filter, spanning 222 papers. 16,042 paths were long enough for the noise screen. No reference-bank hits. This is not evidence that the figures are correct, nor a prevalence estimate. Synthetic tests cover only basic invariants, not benchmark accuracy.
