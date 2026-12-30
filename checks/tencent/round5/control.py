"""Checks on paper-table controls, separate from the two primary cases."""

from verify import F, count, candidates, rows


def main():
    for name, ns in [
        ("cl", [1899, 663, 566, 471, 199]),
        ("logic", [228, 195, 922, 100, 100, 100]),
    ]:
        tests = 0
        for model, *vals in rows(name):
            assert len(vals) == 2 * len(ns)
            for n, m, s in zip(ns, vals[::2], vals[1::2]):
                if m.endswith("†"):
                    continue
                assert next(candidates(n, 3, m, s, 1), None) is not None, (model, m, s)
                tests += 1
        print(name, "3-run mean/SD compatible cells", tests)
    for name, w, wo, g, avg, total in rows("visual"):
        a, b = count(900, w), count(900, wo)
        assert a is not None and b is not None and a - b == count(900, g)
        assert abs(F(total) / 300 - F(avg)) <= F(1, 200) and abs(
            F(total) - F(round(3 * F(total)), 3)
        ) <= F(1, 200)
    print("VisualNeedle checked rows", len(list(rows("visual"))))
    for name, a, b, c, d, e, f in rows("explore"):
        a, b, c, d, e, f = [
            count(n, v)
            for n, v in zip([210, 210, 630, 210, 210, 210], [a, b, c, d, e, f])
        ]
        assert None not in [a, b, c, d, e, f] and d <= c - b - d <= b, name
    print("ExplorationBench compatible rows", len(list(rows("explore"))))
    for name, *vals in rows("c3"):
        v = sum(map(F, vals))
        if abs(v - 100) > F(2, 100):
            print("C3", name, "sum", float(v))
    for name, o, k, c, p in rows("repo"):
        v = (9 * F(k) + F(c)) / 10
        if abs(v - F(o)) > F(1, 10):
            print("RepoProbe", name, "reported", o, "recomputed", float(v))


if __name__ == "__main__":
    main()
