"""Download only the pinned public annotation files / code / embedding weights needed by selected checks."""

import hashlib
import subprocess
import sys
from pathlib import Path

hf = "https://huggingface.co/"
et = (
    hf
    + "datasets/PolyU-ChenLab/ETBench/resolve/2d7bce92b69624c3c26ac054e5d7947463568283/"
)
train = (
    hf
    + "datasets/PolyU-ChenLab/ET-Instruct-164K/resolve/21228a7605fa319a531f704599229e0bb9896b68/"
)
mini = (
    hf
    + "sentence-transformers/all-MiniLM-L6-v2/resolve/1110a243fdf4706b3f48f1d95db1a4f5529b4d41/"
)
files = {
    "ettest.json": et + "annotations/etbench_txt_v1.0.json",
    "etvid.json": et + "annotations/etbench_vid_v1.0.json",
    "ettrain.json": train + "et_instruct_164k_txt.json",
    "ettrainvid.json": train + "et_instruct_164k_vid.json",
    "compute_metrics.py": et + "evaluation/compute_metrics.py",
    "prompts.txt": "https://raw.githubusercontent.com/Jarviswang94/MMSafetyAwareness/500b595c82dfe73d5695bc994d9882a306d2aa1c/data/prompt.txt",
}
for f in "1_Pooling/config.json config.json config_sentence_transformers.json model.safetensors modules.json sentence_bert_config.json special_tokens_map.json tokenizer.json tokenizer_config.json vocab.txt".split():
    files["mini/" + f] = mini + f
hashes = {
    n: h
    for h, n in (
        line.split()
        for line in Path(__file__).with_name("hashes.txt").read_text().splitlines()
    )
}
for name, url in files.items():
    if name.startswith("mini/") and "--weights" not in sys.argv:
        continue
    p = Path(name)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        subprocess.run(
            ["curl", "-fsSL", "--max-time", "180", url, "-o", name], check=True
        )
    if hashlib.sha256(p.read_bytes()).hexdigest() != hashes[name]:
        raise ValueError(name)
    print("OK", name)
