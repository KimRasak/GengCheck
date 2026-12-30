"""Recompute transcribed results. Python 3.9+, no external packages."""

import csv
from collections import Counter
from fractions import Fraction as F
from pathlib import Path


def read(stem):
    with Path(__file__).with_name(stem + ".csv").open(encoding="utf-8") as f:
        return list(csv.reader(f))


def radius(x):
    return F(1, 2 * 10 ** len(x.partition(".")[2]))


def possible(x, n):
    target = F(x) * n / 100
    return abs(target - round(target)) <= radius(x) * n / 100


def srpo():
    data = read("srpo")[1:]
    for n in [2500, 1500, 3000]:
        bad = [
            (dim, m, i, val)
            for dim, m, *vs in data
            for i, val in enumerate(vs)
            if not possible(val, n)
        ]
        print(
            "SRPO assumed votes",
            n,
            "incompatible of 60",
            len(bad),
            "lower/upper",
            Counter(i for _, _, i, _ in bad),
        )
    for dim, method, v, _ in data:
        if not possible(v, 2500):
            print(" Excellent", dim, method, v)
    for n in [multipler * 500 for multipler in (1, 2, 3, 4, 5)]:
        print(" Excellent only", n, "compatible", sum(possible(r[2], n) for r in data))


def speed():
    for table in ["3", "4", "5"]:
        total = bad = 0
        for t, label, lat, rate in read("ocr")[1:]:
            if t != table:
                continue
            total += 1
            lo = (F(lat) - radius(lat)) * (F(rate) - radius(rate))
            hi = (F(lat) + radius(lat)) * (F(rate) + radius(rate))
            if not lo <= 1 <= hi:
                bad += 1
                print(" OCR", label, rate, "expected", round(1 / float(lat), 5))
        print("OCR Table", table, "incompatible", bad, "of", total)
    print("vLLM speedups: latency", 3.032 / 1.408, "page rate", 0.706 / 0.330)


def turbo():
    header, *tasks = read("turbo")
    avg = tasks.pop()
    assert len(tasks) == 23
    for i, name in enumerate(header[1:], 1):
        vals = [
            (r[i], 10 if r[0] in ("AlignmentBench", "MTBench") else 1) for r in tasks
        ]
        m = sum(F(x) * scale for x, scale in vals) / 23
        bound = sum(radius(x) * scale for x, scale in vals) / 23 + radius(avg[i])
        print(
            "TurboS",
            name,
            "reported",
            avg[i],
            "equal weight",
            round(float(m), 4),
            "compatible",
            abs(m - F(avg[i])) <= bound,
        )


def drive():
    columns, base, sft, _, rl, reported = read("drive")
    for task, a, b, c, r in zip(columns[1:], base[1:], sft[1:], rl[1:], reported[1:]):
        print(
            "DRIVE",
            task,
            "delta vs Nemotron",
            round(float(c) - float(a), 3),
            "vs SFT",
            round(float(c) - float(b), 3),
            "relative % vs SFT",
            round((float(c) / float(b) - 1) * 100, 1),
            "table",
            r,
        )


def controls():
    print(
        "MixGRPO reduction %, table / text / fastest",
        [(1 - t / 291.284) * 100 for t in (149.326, 150.839, 83.278)],
    )
    print("FlashVDM decoding and generation", 22.33 / 0.491, 34.85 / 1.041)
    human = [
        (2.75, 2.46, 2.55),
        (2.88, 2.54, 2.65),
        (2.97, 2.48, 2.64),
        (2.94, 2.57, 2.69),
        (2.84, 2.10, 2.34),
        (3.01, 2.61, 2.74),
    ]
    print(
        "HY-MT1.5 weighted 32.5% / 67.5% max error",
        max(abs(0.325 * a + 0.675 * b - c) for a, b, c in human),
    )
    print(
        "HY-MT2 max weighted error",
        max(
            abs((float(a) * 4506 + float(b) * 2838) / 7344 - float(c))
            for _, a, b, c in read("hy-mt2")[1:]
        ),
    )
    print(
        "SAGE-GRPO max unweighted sum error",
        max(abs(F(v) - sum(map(F, x))) for _, v, *x in read("sage")[1:]),
    )
    p = "85.9 75.8 79.2 83.8 79.2 71.9 80.2 70.8 67.9".split()
    print(
        "SAGE-GRPO possible win rates at N=928",
        sum(possible(x, 29 * 32) for x in p),
        "of 9",
    )
    for stage, k, width, x, y, v in read("hils")[1:]:
        ratio = 10 ** ((float(x) - float(y)) / float(width))
        print(
            "HiLS",
            stage,
            k,
            round(ratio, 4),
            v,
            abs(ratio - float(v)) <= float(radius(v)) + 0.001,
        )


if __name__ == "__main__":
    srpo()
    speed()
    turbo()
    drive()
    controls()
    print(
        "OCR public wall time: pages/s AR, DFlash, and speedup",
        930 / 2821.9,
        930 / 1316.5,
        2821.9 / 1316.5,
    )
