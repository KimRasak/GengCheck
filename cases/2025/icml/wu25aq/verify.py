"""Run as a module from repository root with the proceedings PDF as argument."""

import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path
import numpy as np
import pymupdf
from extract import curves

pdf = Path(sys.argv[1]).resolve()
if (
    hashlib.sha256(pdf.read_bytes()).hexdigest()
    != "77529aa5564842c8e182985c1db8580806bfe088c533c413ed3c43399058b09e"
):
    raise SystemExit("Different PDF edition: verify axes and paths before rerunning.")
with pymupdf.open(pdf) as doc:
    paths = [c for page in doc for c in curves(page)]
with tempfile.TemporaryDirectory() as tmp:
    svgfile = Path(tmp) / "page.svg"
    subprocess.run(
        ["pdftocairo", "-f", "8", "-l", "8", "-svg", str(pdf), str(svgfile)], check=True
    )
    lines = svgfile.read_text().splitlines()
# Per-panel path start, SVG translation, PDF zero and top ticks, top rate.
allrates = []
for first, left, y0, y1, top in [
    (35, "310.572", 551.697998, 490.625122, 0.8),
    (39, "428.176", 551.638611, 492.001678, 1.0),
]:
    rates = []
    svg = []
    ticks = []
    for line in lines:
        if left + ", 570.611" not in line:
            continue
        a = re.findall(r"[ML] ([\d.]+) ([\d.]+)", line)
        if not a:
            continue
        x, y = np.array(a, float).T
        if "stroke-dasharray" in line and len(y) == 2 and y[0] == y[1]:
            ticks.append(y[0])
        if "square" in line and len(y) > 20:
            grid = (x - x[0]) / (x[-1] - x[0]) * 63
            if max(abs(grid - grid.round())) >= 0.01:
                raise ValueError("Unexpected x grid")
            svg.append(np.interp(np.arange(64), grid.round(), y))
    if len(svg) != 4:
        raise ValueError("Unexpected SVG paths; check Poppler version")
    for i in range(4):
        x, y = np.array(paths[first + i]["xy"]).T
        rate = (y0 - y) * top / (y0 - y1)
        rates.append(rate)
        alt = (svg[i] - min(ticks)) * top / (max(ticks) - min(ticks))
        delta = max(abs(rate - alt))
        if delta >= 0.0001:
            raise ValueError("Parser disagreement")
        print(
            first + i,
            "svg delta",
            round(delta, 7),
            "end",
            round(rate[-1], 6),
            "grid",
            next(
                (
                    d
                    for d in range(1, 501)
                    if max(abs(rate * d - np.rint(rate * d))) < 0.001
                ),
                None,
            ),
        )
    allrates.append(np.array(rates))
a, b = allrates
for i, size in enumerate([5, 7, 10, 15]):
    k = np.argmax(a[i] - b[i])
    print(
        "B=",
        size,
        "current > ever + 0.001:",
        sum(a[i] - b[i] > 0.001),
        "peak gap at round",
        k + 1,
        "current",
        a[i, k],
        "ever",
        b[i, k],
    )
print("max scaling error", max(abs(b[2] * 128 / 135 - b[3])))
c = np.rint(b * np.array([114, 120, 128, 135])[:, None]).astype(int)
print("equal after scaling:", np.array_equal(c[2], c[3]))
print(
    "shared 30-point window:",
    all(
        np.array_equal(row[k : k + 30], c[2, 9:39]) for row, k in zip(c, [13, 11, 9, 9])
    ),
)
print("round,current5,current7,current10,current15,ever5,ever7,ever10,ever15")
for i, row in enumerate(np.vstack([a, b]).T, 1):
    print(i, *[f"{x:.8f}" for x in row], sep=",")
