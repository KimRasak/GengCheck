"""Check PDF data against CSV, with PyMuPDF 1.26.5. Pass the directory of reviewed PDFs."""

import csv, hashlib, sys
from pathlib import Path
import pymupdf as pdf

root = Path(sys.argv[1])
home = Path(__file__).parent


def doc(f):
    expected = {
        name: h
        for h, name in (
            line.split() for line in (home / "hashes.txt").read_text().splitlines()
        )
    }
    path = root / (f + ".pdf")
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected[path.name]:
        raise ValueError(path)
    return pdf.open(path)


for name in ["sr1", "sr2", "SRPO"]:
    with doc(name) as file:
        page = file[5]
        w = sorted(
            [
                ((x[0] + x[2]) / 2, (x[1] + x[3]) / 2, x[4])
                for x in page.get_text("words")
                if x[4].endswith("%") and x[1] < 360
            ]
        )
        assert len(w) == 66 and set(x[2] for x in w[:6]) == {
            f"{i}%" for i in range(0, 101, 20)
        }
        w = w[6:]
        labels = [
            [k[2][:-1] for k in sorted(w[i : i + 2], key=lambda a: -a[1])]
            for i in range(0, 60, 2)
        ]
        with (home / "srpo.csv").open() as f:
            assert labels == [r[-2:] for r in list(csv.reader(f))[1:]]
        print(name, len(labels), "bars match")
with doc("HiLS-Attention") as file:
    p = file[15]
    bars = [
        d["rect"]
        for d in p.get_drawings()
        if d["fill"]
        and d["rect"].x0 < -1000
        and d["rect"].width > 1000
        and 115 < d["rect"].y0 < 205
    ]
    assert len(bars) == 28
    with (home / "hils.csv").open() as f:
        for i, line in enumerate(csv.DictReader(f)):
            j = 14 * (i // 7) + i % 7
            assert (
                abs(bars[j].x1 - float(line["full_x"])) < 0.001
                and abs(bars[j + 7].x1 - float(line["hils_x"])) < 0.001
            )
    print("HiLS", len(bars), "bar coordinates match")
