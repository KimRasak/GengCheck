"""Offline manifest comparison and strict option-only evaluation. Input paths in fetch.py."""

import collections
import csv
import json
import re
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from random import Random


def load(name):
    return json.loads(Path(name).read_bytes())


def key(r, normal):
    s = Path(r["video"]).stem
    # Strip only the explicit ActivityNet prefix, never truncate other names.
    if (
        normal
        and r["source"] in {"activitynet", "activitynet_captions"}
        and re.fullmatch(r"v_[a-zA-Z0-9_-]{11}", s)
    ):
        return s[2:]
    return s


def overlap(test, train, normal):
    by_id = collections.defaultdict(list)
    for i, row in enumerate(train):
        by_id[key(row, normal)].append((i, row))
    hits = []
    for j, b in enumerate(test):
        for i, a in by_id[key(b, normal)]:
            hits.append(
                (
                    j,
                    i,
                    key(b, normal),
                    b["video"],
                    a["video"],
                    b["task"],
                    a["task"],
                    b["duration"],
                    a["duration"],
                    round(abs(b["duration"] - a["duration"]), 4),
                    Path(a["video"]).name == Path(b["video"]).name,
                )
            )
    return hits


def intervals(prompt):
    # Only the four literal option ranges from the text-mode user prompt.
    opts = re.findall(r"\(([A-D])\) (-?\d+\.\d) - (-?\d+\.\d) seconds", prompt)
    assert [v[0] for v in opts] == list("ABCD")
    return [(int(Decimal(a) * 10), int(Decimal(b) * 10)) for _, a, b in opts]


def predict(prompt):
    opts = intervals(prompt)
    lengths = [b - a for a, b in opts]
    distances = [abs(4 * x - sum(lengths)) for x in lengths]
    zero = [i for i, (a, _) in enumerate(opts) if a == 0]
    closest = [i for i in range(4) if distances[i] == min(distances)]
    return zero, closest


def blind(test):
    rows = [x for x in test if x["task"] == "eca"]
    assert len(rows) == 500
    pred = [predict(x["q"]) for x in rows]
    gt = [x["p"] for x in rows]
    print(
        "Zero-start present, gold among zero-start options:",
        sum(bool(z) for z, c in pred),
        sum(y in z for (z, c), y in zip(pred, gt)),
    )
    out = []
    for name, answers in [
        ("closest", [c for z, c in pred]),
        ("zero then closest", [z or c for z, c in pred]),
    ]:
        first = [a[0] for a in answers]
        hit = sum(i == j for i, j in zip(first, gt))
        fair = sum(Fraction(int(y in a), len(a)) for a, y in zip(answers, gt))
        unique = sum(len(a) == 1 and y in a for a, y in zip(answers, gt))
        print(
            name,
            "first-tie hits",
            hit,
            "uniform tie expected",
            float(fair),
            "ties always wrong",
            unique,
            "out of",
            len(gt),
        )
    rng = Random(2026)
    shuffled = gt[:]
    control = []
    for _ in range(1000):
        rng.shuffle(shuffled)
        control.append(sum(i == j for i, j in zip(first, shuffled)))
    print(
        "Shuffled labels (1000, diagnostic only) mean correct",
        sum(control) / len(control),
        "max",
        max(control),
    )
    with open("blind.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["eca_index", "zero_start", "closest_duration", "selected", "gold"])
        for x, (z, c), p, y in zip(rows, pred, first, gt):
            w.writerow(
                [
                    x["idx"],
                    "".join("ABCD"[i] for i in z),
                    "".join("ABCD"[i] for i in c),
                    "ABCD"[p],
                    "ABCD"[y],
                ]
            )


if __name__ == "__main__":
    test = load("etvid.json")
    train = load("ettrainvid.json")
    print(
        "test rows",
        len(test),
        "train rows",
        len(train),
        "full path matches",
        len({r["video"] for r in test} & {r["video"] for r in train}),
    )
    for normal in (False, True):
        hits = overlap(test, train, normal)
        print(
            "normalize",
            normal,
            "pairs",
            len(hits),
            "test rows",
            len({h[0] for h in hits}),
            "distinct IDs",
            len({h[2] for h in hits}),
            "max duration gap",
            max(h[-2] for h in hits),
            "same-task pairs",
            sum(h[5] == h[6] for h in hits),
        )
    with open("crosswalk.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            [
                "test_row_0",
                "train_row_0",
                "source_id",
                "test_video",
                "train_video",
                "test_task",
                "train_task",
                "test_seconds",
                "train_seconds",
                "gap_seconds",
                "same_filename",
            ]
        )
        w.writerows(hits)
    del train
    text = load("ettest.json")
    assert [(i["video"], i.get("p")) for i in test if i["task"] == "eca"] == [
        (i["video"], i.get("p")) for i in text if i["task"] == "eca"
    ]
    assert overlap(text, load("ettrain.json"), True) == hits
    blind(text)
