---
name: metagenome-evidence-interpreter
description: interpret metagenomic, 16s, microbiome, or microbial differential abundance results from csv, excel, deseq2, maaslin2, and similar outputs in the context of drug intervention, disease models, species background knowledge, local background databases, literature summaries, and public web databases. use when the user provides taxa-level differential results and wants a bilingual chinese-english evidence table, plausibility assessment, mechanism comparison, caveats, and validation suggestions.
---

# Metagenome Evidence Interpreter

Use this skill to explain microbial differential abundance results against experiment context, taxon background knowledge, drug/intervention mechanisms, prior experiments, literature summaries, and public database evidence.

## Core rules

- Separate **observed result** from **background knowledge**, **external evidence**, and **interpretation**.
- Do not claim causality from differential abundance alone.
- Always consider taxonomic rank, annotation reliability, effect size, FDR/q value, model relevance, sample type, time point, and analysis method.
- Prefer conservative language when evidence is indirect, genus-level, strain-specific, model-mismatched, or based on relative abundance only.
- If background evidence is missing, say `insufficient evidence / 证据不足`; do not invent literature or database findings.
- Produce a bilingual Chinese-English table when requested or when the user asks for bilingual output.

## Default workflow

1. **Clarify or infer context**: intervention, disease/model, sample type, organism/host, groups, time point, and expected mechanism.
2. **Validate the differential table**:
   - For `.csv`, `.tsv`, `.xlsx`, DESeq2, or MaAsLin2-like outputs, run `scripts/validate_diff_table.py` when a file is available.
   - If taxon names need cleanup, run `scripts/normalize_taxa_names.py`.
   - If the table is large, run `scripts/summarize_diff_results.py` to identify high-priority taxa.
3. **Select taxa for interpretation**:
   - Prioritize taxa with low FDR/q value, meaningful effect size, biological relevance to the intervention, or repeated signals across methods/time points.
   - Flag low-abundance or non-significant taxa as exploratory.
4. **Gather evidence**:
   - Use user-provided local background CSV/Excel files first.
   - Use user-provided literature summaries next.
   - Use public web/database evidence only when browsing or database access is available; cite sources when web evidence is used.
5. **Interpret each taxon**:
   - Summarize the observed direction and statistics.
   - Normalize taxonomy and avoid overinterpreting the rank.
   - Compare known biology with the drug/intervention mechanism.
   - Compare with prior experiments and literature summaries.
   - Assign an evidence class using `references/evidence_rubric.md`.
   - Add caveats from `references/caveats.md`.
   - Suggest validation experiments.
6. **Produce the report** using `references/output_template.md`.

## When to load references

- Load `references/input_schema.md` when inputs are incomplete, mixed-format, or need column mapping.
- Load `references/evidence_rubric.md` before assigning concordance or evidence levels.
- Load `references/taxonomy_normalization.md` when taxon names are ambiguous, prefixed, genus-level, MAG-like, uncultured, or strain-level.
- Load `references/data_source_workflow.md` when using local background databases, literature summaries, or public web databases.
- Load `references/caveats.md` before writing limitations.
- Load `references/output_template.md` before producing the final bilingual report.
- Load `references/example_cases.md` when the desired tone or level of detail is unclear.

## Supported input formats

- Generic CSV/TSV/Excel differential tables.
- DESeq2-like outputs with fields such as `baseMean`, `log2FoldChange`, `lfcSE`, `stat`, `pvalue`, `padj`.
- MaAsLin2-like outputs with fields such as `feature`, `metadata`, `value`, `coef`, `stderr`, `pval`, `qval`.
- User-provided literature summaries in markdown, txt, doc-like text, or pasted notes.
- Local background databases in CSV/Excel format with taxon, known functions, disease associations, intervention evidence, and citations.

## Interpretation style

Use precise, non-overclaiming language:

- Strong: “supports / 支持”, “is consistent with / 与……一致”
- Moderate: “is compatible with / 与……相容”, “may reflect / 可能反映”
- Weak: “could be related to / 可能相关”, “hypothesis-generating / 假设生成”
- Conflict: “appears inconsistent with / 似乎不一致”, “requires reconciliation / 需要进一步解释”
- Missing: “evidence is insufficient / 证据不足”

Avoid absolute phrasing such as “proves”, “causes”, “confirms mechanism”, or “this species is definitely beneficial/pathogenic” unless the user provides direct causal evidence.
