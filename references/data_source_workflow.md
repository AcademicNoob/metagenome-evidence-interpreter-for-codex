# Data Source Workflow

Use this reference when comparing user results against local databases, literature summaries, prior experiments, or public web databases.

## Source priority

1. User-provided project metadata and contrast definitions.
2. User-provided local background databases in CSV/Excel.
3. User-provided literature summaries or extracted paper notes.
4. User-provided prior experiment result tables.
5. Public web databases or literature search, when browsing/database access is available.

## Local background database expectations

Recommended columns for a local taxon background CSV/Excel:

| Column | Meaning |
|---|---|
| taxon | Taxon name or taxonomy path |
| rank | species/genus/family/etc. |
| aliases | Synonyms or old names, pipe-separated |
| known_functions | Reported functions or ecological traits |
| disease_associations | Disease/phenotype associations |
| intervention_associations | Drug/diet/probiotic/antibiotic evidence |
| direction_evidence | Reported up/down direction in relevant contexts |
| model_context | Human/mouse/in vitro/disease model/sample type |
| evidence_type | review, animal study, human cohort, mechanistic experiment, database annotation, internal experiment |
| citation_or_source | PMID/DOI/URL/internal report name |
| confidence | high/moderate/low if available |
| notes | Caveats and context |

## Literature summary expectations

When using a paper summary, extract:

- taxon name and rank
- disease/model/sample type
- intervention or condition
- direction of change
- measured endpoint
- whether evidence is associative or mechanistic
- citation or source identifier
- limitations

## Public web/database use

When external browsing is available:

- Prefer primary literature, review articles, and reputable biological databases.
- Cite web sources for database or literature claims.
- Do not rely on a web snippet alone for a strong claim.
- If sources conflict, describe both sides and classify the evidence as mixed or conflicting.
- Record the database/source name in the evidence table.

## Prior experiment comparison

When the user provides previous experiment results:

- Match by taxon name after normalization.
- Compare direction, model, intervention class, sample type, time point, and analysis method.
- Classify as replicated, directionally consistent, partially consistent, inconsistent, or not comparable.
- Do not call two results inconsistent if the contrasts are reversed or the reference group is unclear.

## Missing data behavior

If any of these are missing, state the gap:

- contrast direction/reference level
- sample type
- taxonomic rank
- FDR/q value
- local background database match
- literature/source citation

Use `not available / 未提供` rather than guessing.
