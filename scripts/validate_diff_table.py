#!/usr/bin/env python3
"""Validate and normalize microbiome differential abundance tables.

Handles generic CSV/TSV/Excel, DESeq2-like, and MaAsLin2-like outputs.

Usage:
  python validate_diff_table.py diff.csv --outdir outputs
  python validate_diff_table.py deseq2.xlsx --contrast "drug_vs_control" --outdir outputs

Outputs:
- normalized_diff_table.csv
- diff_table_summary.json
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
from pathlib import Path
from typing import Any, Iterable

from normalize_taxa_names import normalize_taxon

ALIASES = {
    "taxon": ["taxon", "taxa", "feature", "features", "species", "genus", "name", "organism", "otu", "asv"],
    "rank": ["rank", "taxonomic_rank", "level"],
    "effect_size": ["log2fc", "log2foldchange", "log2_fold_change", "coef", "coefficient", "effect", "effect_size", "fold_change", "lda"],
    "p_value": ["p", "pval", "p.value", "p_value", "pvalue", "p-value"],
    "q_value": ["fdr", "q", "qval", "q.value", "q_value", "padj", "adj_p", "adjusted_p", "adjusted_p_value"],
    "abundance": ["abundance", "relative_abundance", "mean_abundance", "basemean", "base_mean"],
    "direction": ["direction", "change", "up_down", "trend", "enriched_in"],
    "high_group": ["group_high", "enriched_group", "higher_in", "value", "case_group"],
    "low_group": ["group_low", "reference_group", "lower_in", "control_group"],
    "method": ["method", "analysis", "source"],
}


def canonicalize(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(name).strip().lower())


def read_table(path: Path):
    suffix = path.suffix.lower()
    if suffix in {".csv", ".tsv", ".txt"}:
        with path.open("r", encoding="utf-8-sig", newline="") as f:
            sample = f.read(4096)
            f.seek(0)
            try:
                dialect = csv.Sniffer().sniff(sample, delimiters=",\t;")
                delimiter = dialect.delimiter
            except csv.Error:
                delimiter = "\t" if suffix == ".tsv" else ","
            reader = csv.DictReader(f, delimiter=delimiter)
            rows = list(reader)
            fields = list(reader.fieldnames or [])
            if rows and not any(canonicalize(f) in {canonicalize(a) for a in ALIASES["taxon"]} for f in fields):
                # A common DESeq2 pattern has taxa as row names saved into the first unnamed column.
                first = fields[0] if fields else ""
                if first.startswith("Unnamed") or first == "":
                    for row in rows:
                        row["taxon"] = row.get(first, "")
                    fields.append("taxon")
            return rows, fields
    if suffix in {".xlsx", ".xls"}:
        try:
            import pandas as pd
        except ImportError as exc:
            raise SystemExit("Reading Excel requires pandas and openpyxl/xlrd.") from exc
        df = pd.read_excel(path)
        if not any(canonicalize(c) in {canonicalize(a) for a in ALIASES["taxon"]} for c in df.columns):
            if df.index.name or not isinstance(df.index, type(pd.RangeIndex(start=0, stop=len(df), step=1))):
                df = df.reset_index().rename(columns={df.index.name or "index": "taxon"})
        df = df.fillna("")
        return df.to_dict(orient="records"), list(df.columns.astype(str))
    raise SystemExit(f"Unsupported file extension: {suffix}")


def find_column(fields: list[str], target: str) -> str | None:
    canon_to_field = {canonicalize(f): f for f in fields}
    for alias in ALIASES[target]:
        hit = canon_to_field.get(canonicalize(alias))
        if hit:
            return hit
    return None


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


def infer_format(fields: list[str]) -> str:
    cfields = {canonicalize(f) for f in fields}
    if {"log2foldchange", "pvalue", "padj"}.issubset(cfields) or {"basemean", "log2foldchange"}.issubset(cfields):
        return "deseq2_like"
    if {"feature", "metadata", "value", "coef", "pval", "qval"}.intersection(cfields) and "coef" in cfields:
        return "maaslin2_like"
    return "generic"


def infer_direction(effect: float | None, explicit: str | None = None) -> str:
    if explicit:
        txt = str(explicit).strip().lower()
        if txt in {"up", "increased", "increase", "higher", "positive", "+"}:
            return "up"
        if txt in {"down", "decreased", "decrease", "lower", "negative", "-"}:
            return "down"
        return str(explicit).strip()
    if effect is None:
        return "unknown"
    if effect > 0:
        return "up_or_positive_association"
    if effect < 0:
        return "down_or_negative_association"
    return "no_change"


def significance_label(q_value: float | None, p_value: float | None) -> str:
    if q_value is not None:
        if q_value <= 0.05:
            return "statistically_significant"
        if q_value <= 0.10:
            return "trend_exploratory"
        return "not_robust"
    if p_value is not None:
        if p_value <= 0.05:
            return "nominal_only_no_fdr"
        return "not_robust"
    return "missing_significance"


def write_csv(rows: list[dict], fields: list[str], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate and normalize microbiome differential abundance table.")
    parser.add_argument("input", type=Path, help="Input CSV/TSV/Excel table")
    parser.add_argument("--outdir", type=Path, default=Path("."), help="Output directory")
    parser.add_argument("--contrast", default="", help="Contrast description, e.g. drug_vs_control")
    parser.add_argument("--method", default="", help="Override analysis method label")
    args = parser.parse_args(argv)

    rows, fields = read_table(args.input)
    if not rows:
        raise SystemExit("Input table has no rows.")

    fmt = infer_format(fields)
    colmap = {target: find_column(fields, target) for target in ALIASES}
    missing = [name for name in ["taxon"] if not colmap.get(name)]
    if missing:
        raise SystemExit(f"Missing required column(s): {missing}. Available columns: {fields}")

    normalized: list[dict[str, Any]] = []
    warnings: list[str] = []
    for i, row in enumerate(rows, start=1):
        taxon_raw = row.get(colmap["taxon"], "") if colmap["taxon"] else ""
        taxon_norm, inferred_rank, tax_warning = normalize_taxon(str(taxon_raw))
        effect = to_float(row.get(colmap["effect_size"])) if colmap.get("effect_size") else None
        p_value = to_float(row.get(colmap["p_value"])) if colmap.get("p_value") else None
        q_value = to_float(row.get(colmap["q_value"])) if colmap.get("q_value") else None
        abundance = to_float(row.get(colmap["abundance"])) if colmap.get("abundance") else None
        direction = infer_direction(effect, row.get(colmap["direction"]) if colmap.get("direction") else None)
        rank = str(row.get(colmap["rank"], "") or inferred_rank)
        high_group = str(row.get(colmap["high_group"], "") or "") if colmap.get("high_group") else ""
        low_group = str(row.get(colmap["low_group"], "") or "") if colmap.get("low_group") else ""
        method = args.method or (str(row.get(colmap["method"], "") or "") if colmap.get("method") else fmt)
        sig = significance_label(q_value, p_value)

        row_warnings = []
        if not taxon_norm:
            row_warnings.append("missing_taxon")
        if effect is None:
            row_warnings.append("missing_effect_size")
        if q_value is None:
            row_warnings.append("missing_q_value")
        if tax_warning:
            row_warnings.append(tax_warning)
        if fmt == "deseq2_like" and not args.contrast:
            row_warnings.append("deseq2_contrast_orientation_needed")
        if fmt == "maaslin2_like":
            row_warnings.append("maaslin2_reference_level_should_be_verified")

        if row_warnings:
            warnings.extend([f"row {i}: {w}" for w in row_warnings])

        normalized.append({
            "taxon": taxon_norm,
            "taxon_original": taxon_raw,
            "rank": rank,
            "direction": direction,
            "effect_size": effect if effect is not None else "",
            "p_value": p_value if p_value is not None else "",
            "q_value": q_value if q_value is not None else "",
            "abundance": abundance if abundance is not None else "",
            "high_group": high_group,
            "low_group": low_group,
            "method": method,
            "contrast": args.contrast,
            "significance_label": sig,
            "taxonomy_warning": tax_warning,
            "row_warning": ";".join(row_warnings),
        })

    args.outdir.mkdir(parents=True, exist_ok=True)
    norm_path = args.outdir / "normalized_diff_table.csv"
    fields_out = list(normalized[0].keys())
    write_csv(normalized, fields_out, norm_path)

    significant = sum(1 for r in normalized if r["significance_label"] == "statistically_significant")
    trend = sum(1 for r in normalized if r["significance_label"] == "trend_exploratory")
    up = sum(1 for r in normalized if str(r["direction"]).startswith("up"))
    down = sum(1 for r in normalized if str(r["direction"]).startswith("down"))

    summary = {
        "input": str(args.input),
        "detected_format": fmt,
        "rows": len(normalized),
        "column_mapping": colmap,
        "contrast": args.contrast,
        "significant_q_le_0_05": significant,
        "trend_0_05_to_0_10": trend,
        "up_or_positive": up,
        "down_or_negative": down,
        "normalized_table": str(norm_path),
        "warnings_count": len(warnings),
        "warnings_sample": warnings[:50],
    }
    summary_path = args.outdir / "diff_table_summary.json"
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
