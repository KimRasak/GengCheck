"""Offline consistency checks. Python 3.9+, no third-party modules. Inputs are printed percentages."""

import csv
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path


def rows(name):
    with Path(__file__).with_name(name + ".csv").open(encoding="utf8") as f:
        data = csv.reader(f)
        next(data)
        yield from data


def fits(rate, value):
    # Include both half-unit endpoints to allow unknown tie convention.
    return abs(100 * rate - F(value)) <= F(1, 2 * 10 ** len(value.partition(".")[2]))


def count(n, value):
    # For N<=1350 with these precisions the nearest integer suffices to test existence.
    k = round(F(value) * n / 100)
    return k if fits(F(k, n), value) else None


def stats(rates, m, s, ddof=1):
    avg = sum(rates) / len(rates)
    if not fits(avg, m):
        return False
    var = sum((x - avg) ** 2 for x in rates) / (len(rates) - ddof)
    return max(F(0), F(s) - F(1, 20)) ** 2 <= 10000 * var <= (F(s) + F(1, 20)) ** 2


def candidates(n, r, m, s, ddof, total=None):
    # Enumerate integer success totals, then ordered tuples up to permutation.
    totals = [total] if total is not None else range(n * r + 1)
    for z in totals:
        if not fits(F(z, n * r), m):
            continue
        # Any individual deviation is <= sqrt(r-ddof) times the SD.
        width = 2 * n * (F(s) + F(1, 20)) / 100
        pool = [k for k in range(n + 1) if abs(k - F(z, r)) <= width]
        for first in combinations_with_replacement(pool, r - 1):
            last = z - sum(first)
            if last not in pool or last < first[-1]:
                continue
            v = first + (last,)
            if stats([F(k, n) for k in v], m, s, ddof):
                yield v


def aligned(row, r, ddof):
    cells = [count(45 * r, v) for v in row[8:]]
    if None in cells:
        return False
    sums = [sum(cells[i : i + 3]) for i in (0, 3, 6)]
    choices = [
        {
            perm
            for v in candidates(135, r, row[2 * i + 2], row[2 * i + 3], ddof, z)
            for perm in permutations(v)
        }
        for i, z in enumerate(sums)
    ]
    for trial in product(*choices):
        if stats([F(sum(col), 405) for col in zip(*trial)], *row[:2], ddof):
            return True
    return False


def witness(row, success, denoms):
    # Each column is one trial, each row one subcategory. No actual logs are inferred.
    assert len(success) == len(denoms) == 9
    r = len(success[0])
    assert all(len(a) == len(b) == r for a, b in zip(success, denoms))
    for a, b, val in zip(success, denoms, row[8:]):
        assert all(0 <= u <= v <= 45 for u, v in zip(a, b))
        assert fits(sum(F(u, v) for u, v in zip(a, b)) / r, val)
    for j, idx in enumerate([range(9), range(3), range(3, 6), range(6, 9)]):
        ratios = [
            F(sum(success[i][t] for i in idx), sum(denoms[i][t] for i in idx))
            for t in range(r)
        ]
        assert stats(ratios, *row[2 * j : 2 * j + 2])
    print(
        "Synthetic witness, (correct, valid) per trial:",
        list(zip(map(sum, zip(*success)), map(sum, zip(*denoms)))),
    )


def life():
    models = {name: values for name, *values in rows("life")}
    assert len(models) == 10
    for name, row in models.items():
        bad = [i + 1 for i, v in enumerate(row[8:]) if count(135, v) is None]
        print(
            name,
            "incompatible subcolumns:",
            bad,
            "3-run sample SD:",
            aligned(row, 3, 1),
            "3-run population SD:",
            aligned(row, 3, 0),
            "2-run sample SD:",
            aligned(row, 2, 1),
        )
    row = models["Hy3 preview"]
    for d in (0, 1):
        print(
            "3-run feasible by category, ddof",
            d,
            [bool(list(candidates(135, 3, *row[i : i + 2], d))) for i in (2, 4, 6)],
        )
    witness(
        row,
        [(6, 7), (9, 11), (6, 7), (10, 8), (6, 6), (7, 6), (9, 12), (5, 6), (3, 3)],
        [(45, 45)] * 9,
    )
    witness(
        row,
        [
            (2, 0, 17),
            (0, 21, 9),
            (19, 0, 0),
            (1, 20, 6),
            (0, 0, 18),
            (19, 0, 0),
            (18, 8, 5),
            (0, 5, 11),
            (4, 5, 0),
        ],
        [
            (45, 45, 44),
            (45, 45, 45),
            (44, 43, 45),
            (45, 45, 45),
            (45, 45, 45),
            (44, 43, 45),
            (44, 45, 45),
            (45, 45, 43),
            (45, 45, 41),
        ],
    )


def planning():
    bad = joint_bad = both = 0
    for name, rate, *errors in rows("planning"):
        k = count(467, rate)
        bad += k is None
        if not errors[0]:
            continue
        both += 1
        denominators = []
        for n in range(1, 468):
            amounts = [count(n, e) for e in errors]
            if None not in amounts and sum(amounts) == n:
                denominators.append(n)
        smallest = min(denominators)
        # Even allowing missing trials, semantic failures must be a subset of all failures.
        possible = [
            n
            for n in range(1, 468)
            if (hits := count(n, rate)) is not None and n - hits >= smallest
        ]
        joint_bad += not possible
        print(
            name,
            "successes at N=467:",
            k,
            "minimum semantic errors:",
            smallest,
            "joint possible for some N<=467:",
            bool(possible),
        )
    print(
        "PlanningBench incompatible at 467:",
        bad,
        "of 18; no joint denominator:",
        joint_bad,
        "of",
        both,
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    life()
    planning()
