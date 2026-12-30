"""Run only the pinned upstream multiple-choice scorer and similarity method, offline."""

import ast
import csv
import functools
import hashlib
import json
import os
import re
from pathlib import Path

os.environ["HF_HUB_OFFLINE"] = "1"
import sentence_transformers as st
import torch
from et_audit import predict
from sentence_transformers.util import dot_score

torch.set_num_threads(2)
code = Path("compute_metrics.py").read_bytes()
if (
    hashlib.sha256(code).hexdigest()
    != "ff456bbf562ce401337dc3d266af635eb2199f443a54369c79e62875635aa87f"
):
    raise ValueError("Review script revision")
blocks = [
    f
    for f in ast.parse(code).body
    if getattr(f, "name", "") in ("rvq_eval", "SentenceTransformerSimilarity")
]
ns = {"re": re, "dot_score": dot_score, "torch": torch}
exec(
    compile(ast.Module(body=blocks, type_ignores=[]), "compute_metrics.py", "exec"), ns
)
cls = ns["SentenceTransformerSimilarity"]
sim = cls.__new__(cls)
sim.model = st.SentenceTransformer("./mini", device="cpu", local_files_only=True)
sim.compute_sim = functools.lru_cache(maxsize=20000)(sim.compute_sim)
with open("bonus.csv", "w", newline="") as output:
    w = csv.writer(output, lineterminator="\n")
    w.writerow(["task", "source", "idx", "answer", "gold", "semantic_scores"])
    for file in ("ettest.json", "etvid.json"):
        data = json.load(open(file))
        for task in ["eca", "rar", "rvq"] if file == "ettest.json" else ["eca"]:
            rows = [a for a in data if a["task"] == task]
            assert len(rows) == 500

            def report(name, pred):
                strict = sum(p == x["p"] for p, x in zip(pred, rows))
                fitted = [
                    dict(x, a="Best Option: (" + "ABCDE"[p] + ")")
                    for p, x in zip(pred, rows)
                ]
                result = ns["rvq_eval"](fitted, sim)
                print(
                    file, task, name, "strict", strict, "upstream", result, flush=True
                )
                if name == "fixed A" and file == "ettest.json":
                    extra = 0
                    for x in fitted:
                        if x["p"] == 0:
                            continue
                        if ns["rvq_eval"]([x], sim)["Acc"] == 1:
                            scores = [
                                sim.compute_sim("a)", f"({label}) {option}")
                                for label, option in zip("ABCDE", x["o"])
                            ]
                            assert scores.index(max(scores)) == x["p"]
                            extra += 1
                            w.writerow(
                                [
                                    task,
                                    x["source"],
                                    x["idx"],
                                    "A",
                                    "ABCDE"[x["p"]],
                                    ";".join(f"{s:.6f}" for s in scores),
                                ]
                            )
                    assert abs(result["Acc"] * len(fitted) - strict - extra) < 1e-6

            for i, c in enumerate("ABCDE"[: len(rows[0]["o"])]):
                report("fixed " + c, [i] * len(rows))
            if task == "eca" and file == "ettest.json":
                report(
                    "times only",
                    [(z or c)[0] for z, c in map(lambda a: predict(a["q"]), rows)],
                )
                report(
                    "all wrong control (uses labels)", [(x["p"] + 1) % 4 for x in rows]
                )
