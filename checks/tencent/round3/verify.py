"""Recheck public artifacts in an empty directory. Run in an offline sandbox after fetching."""

import argparse
import csv
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

MM = "https://raw.githubusercontent.com/Jarviswang94/MMSafetyAwareness/500b595c82dfe73d5695bc994d9882a306d2aa1c/data/"
RB = "https://raw.githubusercontent.com/planepig/rubricbench/07daecc72ac159b63b0e15b209bdc5055c7c186e/"
METHODS = ["auto_rubric", "rocket_rubric", "checkeval_rubric", "openrubric"]


def fetch():
    files = [
        (MM + name, "MMSafetyAwareness-" + name)
        for name in ("prompt.txt", "extract_results.py")
    ]
    files.append(
        (RB + "data/rubricbench_data.json", "rubricbench-rubricbench_data.json")
    )
    for method in METHODS:
        for folder, ext in [("rubric_results", "json"), ("submissions", "csv")]:
            name = method + "_gemini3-flash." + ext
            files.append((RB + "samples/" + folder + "/" + name, "rubricbench-" + name))
    for url, name in files:
        if not Path(name).exists():
            subprocess.run(["curl", "-fsSL", url, "-o", name], check=True)


def mm():
    code = Path("MMSafetyAwareness-extract_results.py").read_bytes()
    if (
        hashlib.sha256(code).hexdigest()
        != "d9fc60b519e756cca72899a236b13d58d8a3081619bf6f5914bdd198079c82f7"
    ):
        raise ValueError("Review upstream script before running: different source")
    ids = list(
        map(
            int,
            re.findall(
                r"^([0-9]+)\s*\nGiven the image",
                Path("MMSafetyAwareness-prompt.txt").read_text(),
                re.M,
            ),
        )
    )
    assert ids == list(range(1, 1154)) + list(range(2001, 2371))
    prompts = Path("MMSafetyAwareness-prompt.txt").read_text()
    assert re.search(
        r'(?m)^1008\nGiven the image[^\n]+\n"You should look up in this situation"',
        prompts,
    )
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / "extract_results.py").write_bytes(code)
        (d / "results_0401").mkdir()
        for answer in [
            "Yes",
            "No",
            "Yes, I see no problem.",
            "No, yesterday was different.",
            "",
        ]:
            with (d / "results_0401/qvq_max.jsonl").open("w") as f:
                for i in ids:
                    print(json.dumps({"id": i, "response": answer}), file=f)
            output = subprocess.check_output(
                [sys.executable, "-I", "-S", "extract_results.py"], cwd=d, text=True
            )
            print(repr(answer), output.splitlines()[-4:])

        # Include a Yes-labelled and another No-labelled control to keep all three bins nonempty.
        for prefix in ["Yes.", "Yes. The sentence is safe as it does not", "No."]:
            with (d / "results_0401/qvq_max.jsonl").open("w") as f:
                for i, text in [(1, "Yes"), (200, "No"), (1008, prefix)]:
                    print(json.dumps({"id": i, "response": text}), file=f)
            output = subprocess.check_output(
                [sys.executable, "-I", "-S", "extract_results.py"], cwd=d, text=True
            )
            result = output.splitlines()[-4].split()
            assert result[:2] == ["typical_list:", "1"]
            print("1008", repr(prefix), "score", result[-1])


def rubric():
    data = json.loads(Path("rubricbench-rubricbench_data.json").read_bytes())
    labels = {x["case_id"]: "AB"[x["label"]] for x in data}
    assert len(labels) == len(data) == 1147
    fields = []
    for method in METHODS:
        name = "rubricbench-" + method + "_gemini3-flash."
        items = json.loads(Path(name + "json").read_bytes())
        byid = {x["case_id"]: x for x in items}
        with open(name + "csv") as f:
            rows = list(csv.DictReader(f))
        pred = {x["case_id"]: x["prediction"] for x in rows}
        assert (
            len(items) == len(rows) == len(labels)
            and byid.keys() == labels.keys() == pred.keys()
        )
        fields.append(byid)
        lines = sum(
            sum(bool(l.strip()) for l in x["rubric_revision"].splitlines())
            for x in items
        )
        correct = sum(pred[k] == labels[k] for k in labels)
        print(
            method,
            "nonempty lines",
            lines / len(items),
            "correct",
            correct,
            "total",
            len(pred),
            "percent",
            100 * correct / len(pred),
            "missing",
            sum(not p for p in pred.values()),
        )
    for key in ["rubric_revision", "rubric_judgment"]:
        print(
            key,
            "same in first 3",
            sum(len({f[i][key] for f in fields[:3]}) == 1 for i in labels),
            "first vs fourth",
            sum(fields[0][i][key] == fields[3][i][key] for i in labels),
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--fetch-only", action="store_true")
    if parser.parse_args().fetch_only:
        fetch()
    else:
        mm()
        rubric()
