"""Collect stroked, open, monotone-x vector paths. Page numbers start at 1."""

import sys
import json
import pathlib
import concurrent.futures
import pymupdf as pdf
import numpy as np


def curves(page):
    for d in page.get_cdrawings():
        lines = d["items"]
        if len(lines) < 19 or d["type"] != "s" or any(a[0] != "l" for a in lines):
            continue
        if any(a[2] != b[1] for a, b in zip(lines, lines[1:])):
            continue
        xy = [lines[0][1]] + [a[2] for a in lines]
        x, y = np.asarray(xy).T
        if np.any(np.diff(x) < 0) or np.ptp(x) < 15 or np.ptp(y) < 1:
            continue
        yield dict(page=page.number + 1, color=d.get("color"), xy=xy)


def extract(path):
    dest = path.with_suffix(".json")
    if dest.exists():
        return
    try:
        with pdf.open(path) as doc:
            rows = [c for page in doc for c in curves(page)]
        dest.write_text(json.dumps(rows))
    except Exception as e:
        print(path, e, file=sys.stderr)


if __name__ == "__main__":
    with concurrent.futures.ProcessPoolExecutor(3) as pool:
        list(pool.map(extract, pathlib.Path(".").glob("*.pdf")))
