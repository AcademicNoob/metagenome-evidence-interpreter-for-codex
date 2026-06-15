#!/usr/bin/env python3
"""Summarize normalized microbiome differential abundance results.

Usage:
  python summarize_diff_results.py normalized_diff_table.csv --top 20 --output priority_taxa.csv

Expected input is the output from validate_diff_table.py, but generic tables with similar
columns can also work.
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path
from typing import Any, Iterable


def to_float(value: Any) -> float | None:
    if value is None:
        return None
    text = str(value).strip()
    if text == "" or text.lower() in {"na", "nan", "none", "null"}:
        return None
    try:
        x = float(text)
    except ValueError:
        return None
    if math.isnan(x) or math.isinf(x):
        return None
    return x


def read_csv(path: Path) -> tuple[list[dict], list[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        return rows, list(reader.fieldnames or [])


def priority_score(row: dict) -> float:
    q = to_float(row.get("q_value"))
    p = to_float(row.get("p_value"))
    effect = to_float(row.get("effect_size"))
    score = 0.0
    if q is not None:
        if q <= 0.05:
            score += 4
        elif q <= 0.10:
            score += 2
        else:
            score += max(0, 1 - min(q, 1))
    elif p is not None and p <= 0.05:
        score += 1
    if effect is not None:
        score += min(abs(effect), 3)
    warning = str(row.get("taxonomy_warning", "")) + str(row.get("row_warning", ""))
    if "species" in str(row.get("rank", "")).lower():
        score += 0.5
    if any(term in warning for term in ["uncultured", "unclassified", "ambiguous", "family_level", "genus_level"]):
        score -= 1
    return score


def write_csv(rows: list[dict], fields: list[str], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize priority taxa from normalized differential table.")
    parser.add_argument("input", type=Path, help="Input normalized CSV")
    parser.add_argument("--top", type=int, default=30, help="Number of priority taxa to output")
    parser.add_argument("--output", type=Path, help="Output CSV path")
    args = parser.parse_args(argv)

    rows, fields = read_csv(args.input)
    if not rows:
        raise SystemExit("Input table has no rows.")

    for row in rows:
        row["priority_score"] = f"{priority_score(row):.3f}"

    sorted_rows = sorted(rows, key=lambda r: float(r["priority_score"]), reverse=True)
    selected = sorted_rows[: args.top]
    out_fields = list(fields)
    if "priority_score" not in out_fields:
        out_fields.append("priority_score")
    output = args.output or args.input.with_name("priority_taxa.csv")
    write_csv(selected, out_fields, output)

    up = sum(1 for r in rows if str(r.get("direction", "")).startswith("up"))
    down = sum(1 for r in rows if str(r.get("direction", "")).startswith("down"))
    sig = sum(1 for r in rows if str(r.get("significance_label", "")) == "statistically_significant")
    print(f"rows={len(rows)} significant={sig} up_or_positive={up} down_or_negative={down} priority_output={output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
