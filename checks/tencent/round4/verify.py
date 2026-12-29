"""Source-pinned checks. See README; run offline after downloading and reviewing files."""

import argparse
import csv
import hashlib
import json
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

S = "3ac2cc1d344dbdb316006a425e8c640c315ff3a0"
E = "60be837d9973d98840afc210ccdaeb39896c0283"
SS = "zrchen03/SnapBench"
EE = "mengze-hong/ExhibitionBench"
files = [
    "data/meip_samples.jsonl",
    "results/tables/sota_main_table_shot0.csv",
    "results/baselines_pred/rag_kg_meip_pred.jsonl",
    "results/baselines_pred/sbert_meip_pred.jsonl",
    "results/meip_gpt-5.2_shot0.json",
    "results/meip_gpt-5.2_shot0_v3fixed.json",
]
fixed = {
    "benchmark/snap_bench.json": "4e34ea5f4238ffca5ab476b8327ccd2eeb8050a8184d0ee4d41e638371391d95",
    "snapbench/conditions.py": "418b3638337ce6adcf8b44eeabb43dab3ada08cdfd8a71888b716481311c7711",
    "snapbench/data.py": "90f1533c1640f58920d431671a1b607015e2304c8fc3ee5ff8e95da0f56c88aa",
    "snapbench/metrics.py": "98e593d62fea7e59703947abda6f037cdda06db190983cbf0c1bd7b454ee0bd5",
}


def get(url, target):
    target.parent.mkdir(exist_ok=True, parents=True)
    if not target.exists():
        subprocess.run(
            ["curl", "-fsSL", "--max-time", "90", url, "-o", str(target)], check=True
        )


def inventory():
    tree = json.loads(Path("SnapBench.json").read_bytes())
    assert tree["sha"] == S and not tree["truncated"]
    gallery = {
        i["path"].split("/")[-1]: i["sha"]
        for i in tree["tree"]
        if i["path"].startswith("bench_images/gallery/") and i["type"] == "blob"
    }
    raw = json.loads(Path("SnapBench/benchmark/snap_bench.json").read_bytes())
    pairs = []
    keys = set()
    for row in raw:
        a = row["gallery"]["gt"]
        b = row["gallery"]["hard_negative"]
        keys.update((i["local"], i["caption"]) for i in a + b)
        for pos in a:
            for neg in b:
                if (
                    gallery[pos["local"]] == gallery[neg["local"]]
                    and pos["caption"] == neg["caption"]
                ):
                    pairs.append((row["query_id"], pos["local"], neg["local"]))
    assert len(raw) == 1145 and len(keys) == 9085
    print(
        "Gallery (filename, caption) keys:",
        len(keys),
        "(Git blob, caption) keys:",
        len({(gallery[k], c) for k, c in keys}),
    )
    return pairs


def download():
    for name in files:
        get(
            f"https://raw.githubusercontent.com/{EE}/{E}/{name}",
            Path("ExhibitionBench") / name,
        )
    for name in fixed:
        get(
            f"https://raw.githubusercontent.com/{SS}/{S}/{name}",
            Path("SnapBench") / name,
        )
    get(
        f"https://api.github.com/repos/{SS}/git/trees/{S}?recursive=1",
        Path("SnapBench.json"),
    )
    for name in sorted({k for _, p, n in inventory() for k in (p, n)}):
        assert Path(name).name == name
        get(
            f"https://media.githubusercontent.com/media/{SS}/{S}/bench_images/gallery/{name}",
            Path("media") / name,
        )


def snap():
    import numpy as np

    with tempfile.TemporaryDirectory() as d:
        for name, h in fixed.items():
            data = (Path("SnapBench") / name).read_bytes()
            if hashlib.sha256(data).hexdigest() != h:
                raise ValueError(name)
            path = Path(d) / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_bytes(data)
        (Path(d) / "snapbench/__init__.py").touch()
        sys.path.insert(0, d)
        from snapbench.data import SnapBench
        from snapbench.metrics import recall_from_scores

        ds = SnapBench(root=d)
        byid = {q.query_id: q for q in ds.queries}
        ids = [g.item_id for g in ds.gallery]
        gallery = {g.item_id: g for g in ds.gallery}
        pairs = inventory()
        out = []
        for q, p, n in pairs:
            item = byid[q]
            (a,) = [i for i in item.positive_ids if gallery[i].local == p]
            (b,) = [i for i in item.hard_negative_ids if gallery[i].local == n]
            content = (Path("media") / p).read_bytes()
            assert (
                content
                and not content.startswith(b"version https://git-lfs")
                and content == (Path("media") / n).read_bytes()
            )
            assert (
                gallery[a].caption == gallery[b].caption and b not in item.positive_ids
            )
            scores = np.zeros((1, len(ids)))
            scores[0, [ids.index(a), ids.index(b)]] = 1

            def score(order):
                return recall_from_scores(scores, order, [item.positive_ids], k=1)

            swapped = ids.copy()
            swapped[ids.index(a)], swapped[ids.index(b)] = b, a
            out.append(
                (
                    q,
                    p,
                    n,
                    hashlib.sha256(content).hexdigest(),
                    score(ids),
                    score(swapped),
                )
            )
        assert all(u != v for *_, u, v in out)
        print(
            "SnapBench collisions:",
            len(out),
            "queries:",
            len({r[0] for r in out}),
            "images:",
            len({k for _, p, n in pairs for k in (p, n)}),
        )
        with open("pairs.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(
                [
                    "query",
                    "positive",
                    "hard_negative",
                    "image_sha256",
                    "synthetic_R1",
                    "swapped_R1",
                ]
            )
            w.writerows(out)


def exhibition():
    base = Path("ExhibitionBench")
    gold = {
        i["id"]: i for i in map(json.loads, (base / files[0]).read_text().splitlines())
    }
    assert len(gold) == 1409
    table = list(csv.DictReader((base / files[1]).read_text().splitlines()))
    rows = [i for i in table if i["model"].startswith(("Qwen", "Llama"))]
    assert len(rows) == 7
    for i in rows:
        print(i["model"], i["meip_n"], i["meip_hit1"], i["meip_mrr"])
    for filename in files[2:4]:
        pred = defaultdict(list)
        for line in (base / filename).read_text().splitlines():
            a = json.loads(line)
            pred[a["id"]].append(a["ranked_ids"])
        ranks = []
        for k in sorted(gold.keys() & pred.keys()):
            candidates = gold[k].get("candidate_ids") or [
                i["id"] for i in gold[k]["candidates"]
            ]
            assert set(pred[k][-1]) == set(candidates)
            ranks.append(pred[k][-1].index(gold[k]["gold_id"]) + 1)
        print(
            filename,
            "rows",
            sum(map(len, pred.values())),
            "IDs",
            len(pred),
            "matched",
            len(ranks),
            "hits",
            ranks.count(1),
            "Hit@1",
            ranks.count(1) / len(ranks),
            "MRR",
            round(sum(1 / r for r in ranks) / len(ranks), 6),
        )
    for f in files[4:]:
        j = json.loads((base / f).read_bytes())
        print(f, j["n_samples"], j["mrr"])


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--fetch-only", action="store_true")
    if p.parse_args().fetch_only:
        download()
    else:
        snap()
        exhibition()
