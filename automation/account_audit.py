#!/usr/bin/env python3
"""Review a synthetic account inventory against the sample AC-2 lab rules."""

import argparse
import csv
import os
import re
import sys
import tempfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["account_id", "account_type", "enabled", "last_sign_in", "approved"]
REPORT_FIELDS = [
    "evidence_type", "control_id", "as_of", "threshold_days",
    "account_id", "account_type", "enabled", "last_sign_in", "approved",
    "inactive_days", "status", "reason",
]


def parse_date(value):
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return date.fromisoformat(value)
    raise ValueError(f"expected a date in YYYY-MM-DD format: {value!r}")


def assess(row, days, threshold):
    if row["enabled"] == "false":
        return "SKIP", "disabled_account"
    if row["approved"] == "false":
        return "FLAG", "enabled_without_approval"
    if row["account_type"] == "service":
        return "REVIEW", "service_account_review"
    if days is None:
        return "REVIEW", "missing_sign_in"
    if days >= threshold:
        return "FLAG", "inactivity_threshold_met"
    return "CLEAR", "sample_checks_clear"


def review_inventory(input_path, as_of, threshold):
    results = []
    seen = set()
    with input_path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("unexpected CSV header. Use data/accounts.synthetic.csv as the schema.")
        for row in reader:
            line = reader.line_num
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"line {line}: expected {len(FIELDS)} columns")
            account_id = row["account_id"]
            if not re.fullmatch(r"(?:user|svc)-[0-9]{3}", account_id) or account_id in seen:
                raise ValueError(f"line {line}: invalid or duplicate synthetic account ID")
            seen.add(account_id)
            if row["account_type"] not in {"human", "service"}:
                raise ValueError(f"line {line}: account_type must be human or service")
            if row["enabled"] not in {"true", "false"} or row["approved"] not in {"true", "false"}:
                raise ValueError(f"line {line}: enabled and approved must be true or false")
            try:
                last_sign_in = parse_date(row["last_sign_in"]) if row["last_sign_in"] else None
            except ValueError as error:
                raise ValueError(f"line {line}: {error}") from error
            days = (as_of - last_sign_in).days if last_sign_in is not None else None
            if days is not None and days < 0:
                raise ValueError(f"line {line}: last_sign_in occurs after the assessment date")
            status, reason = assess(row, days, threshold)
            results.append({
                **row,
                "evidence_type": "synthetic_lab_run",
                "control_id": "AC-2",
                "as_of": as_of.isoformat(),
                "threshold_days": threshold,
                "inactive_days": days,
                "status": status,
                "reason": reason,
            })
    if not results:
        raise ValueError("the inventory must have at least one account")
    return results


def write_report(output_path, results):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="", dir=output_path.parent, delete=False
        ) as destination:
            temporary_path = Path(destination.name)
            writer = csv.DictWriter(destination, fieldnames=REPORT_FIELDS)
            writer.writeheader()
            writer.writerows(results)
        os.replace(temporary_path, output_path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=ROOT / "data/accounts.synthetic.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "outputs/ac2-findings.csv")
    parser.add_argument("--as-of", default="2026-03-01", help="assessment date (YYYY-MM-DD)")
    parser.add_argument("--threshold-days", type=int, default=30)
    args = parser.parse_args()
    try:
        as_of = parse_date(args.as_of)
        if args.threshold_days < 1:
            raise ValueError("--threshold-days must be positive")
        if args.input.resolve() == args.output.resolve():
            raise ValueError("input and output paths must differ")
        results = review_inventory(args.input, as_of, args.threshold_days)
        write_report(args.output, results)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Account review failed: {error}", file=sys.stderr)
        return 2

    print(f"Synthetic AC-2 lab run · {as_of} · {len(results)} accounts")
    for status in ("FLAG", "REVIEW", "CLEAR", "SKIP"):
        count = sum(row["status"] == status for row in results)
        print(f"  {status}: {count}")
    print(f"Report: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
