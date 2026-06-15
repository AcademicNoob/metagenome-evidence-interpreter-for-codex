#!/usr/bin/env python3
"""Normalize microbiome taxon names for display and matching.

Usage:
  python normalize_taxa_names.py input.csv --taxon-column taxon --output normalized.csv
  python normalize_taxa_names.py input.xlsx --taxon-column feature --output normalized.csv

The script preserves the original taxon string and adds:
- taxon_normalized: readable cleaned taxon name
- inferred_rank: species/genus/family/etc. when detectable
- taxonomy_warning: conservative interpretation warnings
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path
from typing import Iterable

RANK_PREFIXES = {
    "k": "kingdom",
    "p": "phylum",
    "c": "class",
    "o": "order",
    "f": "family",
    "g": "genus",
    "s": "species",
    "t": "strain",
}

AMBIGUOUS_PATTERNS = [
    (re.compile(r"uncultured|unclassified|unknown|metagenome|bacterium", re.I), "ambiguous_or_uncultured_taxon"),
    (re.compile(r"\bsp\.?\b", re.I), "species_not_resolved"),
    (re.compile(r"MAG|metagenome-assembled", re.I), "mag_or_assembly_based_taxon"),
]


def read_table(path: Path):
    suffix = path.suffix.lower()
    if suffix in {".csv", ".tsv", ".txt"}:
        delimiter = "\t" if suffix == ".tsv" else None
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            sample = f.read(4096)
            f.seek(0)
            if delimiter is None:
                dialect = csv.Sniffer().sniff(sample, delimiters=",\t;")
                delimiter = dialect.delimiter
            reader = csv.DictReader(f, delimiter=delimiter)
            rows = list(reader)
            return rows, list(reader.fieldnames or [])
    if suffix in {".xlsx", ".xls"}:
        try:
            import pandas as pd
        except ImportError as exc:
            raise SystemExit("Reading Excel requires pandas and openpyxl/xlrd.") from exc
        df = pd.read_excel(path)
        return df.fillna("").to_dict(orient="records"), list(df.columns.astype(str))
    raise SystemExit(f"Unsupported file extension: {suffix}")


def write_csv(rows: list[dict], fields: list[str], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def split_taxonomy(value: str) -> list[str]:
    value = str(value or "").strip()
    if not value:
        return []
    parts = re.split(r"[;|]", value)
    return [p.strip() for p in parts if p.strip()]


def infer_rank_from_part(part: str) -> tuple[str | None, str]:
    m = re.match(r"^([kpcofgst])__\s*(.*)$", part.strip(), re.I)
    if m:
        prefix = m.group(1).lower()
        return RANK_PREFIXES.get(prefix), m.group(2).strip()
    return None, part.strip()


def normalize_taxon(value: str) -> tuple[str, str, str]:
    original = str(value or "").strip()
    if not original:
        return "", "", "missing_taxon"

    parts = split_taxonomy(original)
    inferred_rank = ""
    cleaned_parts: list[tuple[str | None, str]] = []
    for part in parts or [original]:
        rank, cleaned = infer_rank_from_part(part)
        if cleaned:
            cleaned_parts.append((rank, cleaned))
            if rank:
                inferred_rank = rank

    # Prefer the deepest non-empty annotated taxon; otherwise use the original cleaned token.
    deepest = ""
    for rank, cleaned in cleaned_parts:
        if cleaned and cleaned not in {"__", "_"}:
            deepest = cleaned
            if rank:
                inferred_rank = rank

    if not deepest:
        deepest = re.sub(r"^[a-z]__", "", original, flags=re.I)

    display = deepest.replace("_", " ").strip()
    display = re.sub(r"\s+", " ", display)

    warnings: list[str] = []
    for pattern, label in AMBIGUOUS_PATTERNS:
        if pattern.search(original) or pattern.search(display):
            warnings.append(label)
    if inferred_rank and inferred_rank not in {"species", "strain"}:
        warnings.append(f"{inferred_rank}_level_only")

    return display, inferred_rank, ";".join(dict.fromkeys(warnings))


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Normalize microbiome taxon names.")
    parser.add_argument("input", type=Path, help="Input CSV/TSV/Excel table")
    parser.add_argument("--taxon-column", default="taxon", help="Column containing taxon names")
    parser.add_argument("--output", type=Path, help="Output CSV path")
    args = parser.parse_args(argv)

    rows, fields = read_table(args.input)
    if not rows:
        raise SystemExit("Input table has no rows.")
    if args.taxon_column not in fields:
        raise SystemExit(f"Taxon column '{args.taxon_column}' not found. Available columns: {fields}")

    out_fields = list(fields)
    for col in ["taxon_original", "taxon_normalized", "inferred_rank", "taxonomy_warning"]:
        if col not in out_fields:
            out_fields.append(col)

    for row in rows:
        original = str(row.get(args.taxon_column, ""))
        normalized, rank, warning = normalize_taxon(original)
        row["taxon_original"] = original
        row["taxon_normalized"] = normalized
        row["inferred_rank"] = rank
        row["taxonomy_warning"] = warning

    output = args.output or args.input.with_suffix(".taxa_normalized.csv")
    write_csv(rows, out_fields, output)
    print(str(output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
