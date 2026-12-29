"""Candidate generation, not a significance test or an intent classifier."""

import collections
import json
import pathlib
import numpy as np


def signature(y):
    v = np.diff(y, 2)
    norm = np.linalg.norm(v)
    if (
        norm < 0.1
        or np.max(abs(v)) > 0.75 * norm
        or np.count_nonzero(abs(v) > 0.01) < 14
    ):
        return None
    return v / norm


def load():
    groups = collections.defaultdict(list)
    for f in sorted(pathlib.Path(".").glob("*.json")):
        for i, right in enumerate(json.loads(f.read_text())):
            x, y = np.asarray(right["xy"]).T
            s = signature(y)
            if s is not None:
                groups[len(y)].append((f.stem, i, right["page"], s, y, x))
    return groups


def pairs(rows):
    a = np.stack([right[3] for right in rows])
    for start in range(0, len(rows), 512):
        sims = np.einsum("ik,jk->ij", a[start : start + 512], a)
        assert np.isfinite(sims).all() and abs(sims).max() < 1.00001
        for u, v in zip(*np.where(abs(sims) > 0.995)):
            if start + u <= v:
                continue
            left, right = rows[start + u], rows[v]
            if (
                left[0] == right[0]
                and left[2] == right[2]
                and abs(left[5][0] - right[5][0]) < 1
                and np.max(abs(left[4] - right[4])) < 0.01
            ):
                continue
            slope, offset = np.polyfit(left[4], right[4], 1)
            err = np.max(abs(slope * left[4] + offset - right[4]))
            yield (*left[:3], *right[:3], len(left[4]), sims[u, v], slope, err)


def noise(rows):
    # Search the first block of 40 samples; only a screen for a follow-up full fit.
    seeds = [
        0,
        1,
        2,
        3,
        7,
        10,
        11,
        13,
        21,
        23,
        42,
        100,
        123,
        1234,
        2020,
        2021,
        2022,
        2023,
        2024,
        2025,
    ]
    bank = []
    labels = []
    for seed in seeds:
        for rng in [np.random.RandomState, np.random.default_rng]:
            for dist in ["normal", "uniform"]:
                z = getattr(rng(seed), dist)(size=540)
                v = np.lib.stride_tricks.sliding_window_view(np.diff(z, 2), 38)
                bank.append(v / np.linalg.norm(v, axis=1)[:, None])
                labels.append((seed, rng.__name__, dist))
    bank = np.vstack(bank).astype("f")
    for i in range(0, len(rows), 256):
        block = rows[i : i + 256]
        d = np.diff(np.stack([right[4][:40] for right in block]), 2)
        score = abs(
            np.einsum(
                "ik,jk->ij",
                (d / np.maximum(1e-9, np.linalg.norm(d, axis=1)[:, None])).astype("f"),
                bank,
            )
        )
        assert np.isfinite(score).all() and score.max() < 1.00001
        for k, best in enumerate(score.argmax(axis=1)):
            if score[k, best] > 0.90:
                yield (*block[k][:3], score[k, best], *labels[best // 501], best % 501)


if __name__ == "__main__":
    g = load()
    print("rough paths:", sum(map(len, g.values())))
    with open("pairs.tsv", "w") as f:
        for group in g.values():
            for row in pairs(group):
                print(*row, sep="\t", file=f)
    with open("noise.tsv", "w") as f:
        for row in noise(
            [right for n, group in g.items() if n >= 40 for right in group]
        ):
            print(*row, sep="\t", file=f)
