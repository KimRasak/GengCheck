"""Run inside a private data directory containing the ICML 2025 proceedings HTML as index."""

import concurrent.futures
import html
import pathlib
import re
import subprocess
import sys

pattern = r"reinforcement learning|federated|policy optimiz|off.policy|multi.agent|bandit|distillation|fine.tuning|pre.training|continual learning|regret|convergence|stochastic gradient|optimization"
papers = []
for block in pathlib.Path("index").read_text().split('<div class="paper">')[1:]:
    title = html.unescape(block.split('class="title">')[1].split("</p>")[0])
    link = re.search(
        r"https://raw.github\w*\.com/mlresearch/v267/main/assets/(\w+)/\1.pdf", block
    )
    if link and re.search(pattern, title, re.I):
        papers.append((link[1], title, link[0]))
papers.sort(
    key=lambda p: (
        not bool(
            re.search(
                "reinforcement learning|federated|policy optimiz|off.policy|multi.agent|bandit",
                p[1],
                re.I,
            )
        )
    )
)
papers = papers[: int(sys.argv[1])]
pathlib.Path("papers.tsv").write_text("".join("\t".join(row) + "\n" for row in papers))


def fetch(row):
    key, _, url = row
    path = pathlib.Path(key + ".pdf")
    if path.exists():
        return
    tmp = path.with_suffix(".part")
    if subprocess.call(["curl", "-fsL", "--max-time", "90", "-o", str(tmp), url]) == 0:
        with tmp.open("rb") as f:
            if f.read(5) == b"%PDF-":
                tmp.replace(path)


with concurrent.futures.ThreadPoolExecutor(8) as pool:
    list(pool.map(fetch, papers))
