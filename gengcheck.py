"""Check manually aligned CSV rows. No inference about intent."""

import argparse
import csv
from decimal import Decimal, InvalidOperation
import json


def check(mode, source, tol):
    if not tol.is_finite() or tol < 0:
        raise ValueError("tolerance must be finite and nonnegative")
    rows = csv.reader(source)
    header = next(rows, [])
    if mode == "means":
        if len(header) < 3 or header[0] != "label" or header[-1] != "reported":
            raise ValueError("expected label,one or more score columns,reported")
    elif header != ["label", "current", "ever"]:
        raise ValueError("expected label,current,ever")
    previous = None
    count = 0
    findings = []
    for count, row in enumerate(rows, 1):
        if len(row) != len(header):
            raise ValueError(f"row {count}: incorrect column count")
        try:
            values = [Decimal(x) for x in row[1:]]
            if not all(x.is_finite() for x in values):
                raise InvalidOperation
        except InvalidOperation as e:
            raise ValueError(f"row {count}: expected finite numbers") from e

        def flag(rule, **data):
            findings.append(dict(row=count, label=row[0], rule=rule, **data))

        if mode == "means":
            *scores, reported = values
            total = sum(scores)
            n = len(scores)
            if abs(total - reported * n) > tol * n:
                flag("mean_mismatch", reported=reported, mean=total / n)
        else:
            current, ever = values
            if not all(0 <= x <= 1 for x in values):
                raise ValueError(f"row {count}: rates must be fractions in [0,1]")
            if current > ever + tol:
                flag("current_exceeds_ever", current=current, ever=ever)
            if previous is not None and ever + tol < previous:
                flag("cumulative_decrease", previous=previous, ever=ever)
            previous = ever
    if not count:
        raise ValueError("no data rows")
    return dict(mode=mode, rows=count, tolerance=tol, findings=findings)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["means", "metrics"])
    parser.add_argument("csv_file", type=argparse.FileType("r", encoding="utf-8-sig"))
    parser.add_argument(
        "--tol", help="absolute tolerance (means: 0.01, metrics: 0.001)"
    )
    args = parser.parse_args()
    try:
        tol = Decimal(
            args.tol
            if args.tol is not None
            else ("0.01" if args.mode == "means" else "0.001")
        )
        print(
            json.dumps(
                check(args.mode, args.csv_file, tol),
                default=str,
                ensure_ascii=False,
                indent=2,
            )
        )
    except (ValueError, InvalidOperation) as e:
        parser.error(str(e))
