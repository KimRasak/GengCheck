"""Validate index.csv and rebuild the browsing section of cases/README.md."""

import csv
from datetime import date
from pathlib import Path
from itertools import groupby

root = Path(__file__).resolve().parent
with (root / "index.csv").open(encoding="utf8") as f:
    rows = list(csv.DictReader(f))
ids = set()
for r in rows:
    key = f"{r['year']}/{r['venue'].lower()}/{r['paper']}"
    if r["id"] in ids or r["id"] != f"GC-{r['year']}-{r['venue']}-{r['paper']}":
        raise ValueError(key)
    ids.add(r["id"])
    if r["status"] not in {"待澄清", "已解释", "已更正", "撤回记录"}:
        raise ValueError(key)
    date.fromisoformat(r["updated"])
    if r["record"] != key + "/README.md" or not (root / r["record"]).is_file():
        raise ValueError(key)
page = root / "README.md"
marker = "<!-- generated -->"
header = page.read_text().split(marker)[0]
output = [header + marker, ""]
rows.sort(key=lambda r: (-int(r["year"]), r["venue"], r["paper"]))
for (year, venue), group in groupby(rows, lambda r: (r["year"], r["venue"])):
    output.extend(
        [
            f"### {venue} {year}",
            "",
            "| 论文 | 位置 | 核查项 | 状态 | 更新 |",
            "|---|---|---|---|---|",
        ]
    )
    for r in group:
        output.append(
            "| [{}]({}) | {} | {} | {} | {} |".format(
                r["title"].replace("|", "\\|"),
                r["record"],
                r["location"],
                r["checks"].replace(";", ", "),
                r["status"],
                r["updated"],
            )
        )
    output.append("")
page.write_text("\n".join(output))
