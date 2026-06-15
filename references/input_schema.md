# Input Schema

Use this reference to map heterogeneous microbiome differential abundance outputs into a normalized interpretation table.

## Minimum experiment context

Ask for or infer these fields when possible:

| Field | Chinese label | Notes |
|---|---|---|
| intervention | 干预物 | Drug, compound, diet, genetic perturbation, probiotic, antibiotic, etc. |
| mechanism_hypothesis | 预期机制 | Anti-inflammatory, barrier repair, bile acid modulation, immune activation, etc. |
| model | 模型 | Human cohort, mouse model, disease model, in vitro, FMT, etc. |
| disease_or_phenotype | 疾病/表型 | IBD, obesity, tumor, infection, metabolic syndrome, etc. |
| sample_type | 样本类型 | Feces, cecal content, colon mucosa, ileum, plasma, etc. |
| groups | 分组 | Control vs treatment names and baseline design. |
| time_point | 时间点 | Sampling day or duration after intervention. |
| method | 差异分析方法 | DESeq2, MaAsLin2, ANCOM-BC, LEfSe, ALDEx2, etc. |

## Normalized taxon-level columns

The interpreter should internally normalize inputs toward this schema:

| Normalized column | Chinese label | Required | Accepted aliases |
|---|---|---:|---|
| taxon | 物种/分类单元 | yes | taxon, taxa, feature, species, genus, name, organism, row index |
| rank | 分类层级 | no | rank, taxonomic_rank, level |
| direction | 变化方向 | yes if no effect size | direction, change, up_down, enriched_in |
| effect_size | 效应量 | preferred | log2fc, log2foldchange, coef, coefficient, fold_change, lda |
| p_value | p 值 | preferred | p, pval, p.value, p_value, pvalue |
| q_value | FDR/q 值 | preferred | fdr, q, qval, q_value, padj, adj_p, adjusted_p_value |
| abundance | 丰度 | no | abundance, relative_abundance, basemean, mean_abundance |
| high_group | 富集组 | no | group_high, enriched_group, value, metadata level |
| low_group | 对照/低丰度组 | no | group_low, reference_group |
| method | 方法 | no | method, analysis, source |
| notes | 备注 | no | note, notes, comment |

## DESeq2 mapping

Typical columns:

- `log2FoldChange` → `effect_size`
- `pvalue` → `p_value`
- `padj` → `q_value`
- `baseMean` → `abundance`
- row names or `taxon`/`feature` column → `taxon`

Direction convention: if `log2FoldChange > 0`, taxon is enriched in the numerator condition of the DESeq2 contrast. If the contrast orientation is unknown, explicitly state that direction depends on the contrast definition.

## MaAsLin2 mapping

Typical columns:

- `feature` → `taxon`
- `coef` → `effect_size`
- `pval` → `p_value`
- `qval` → `q_value`
- `metadata` and `value` → exposure variable and group/level being compared

Direction convention: positive `coef` usually indicates a positive association with the specified metadata value/level, but always verify the model formula and reference level.

## Significance labels

Use these default labels unless the user provides project-specific thresholds:

| q_value/FDR | Label | Chinese label |
|---:|---|---|
| <= 0.05 | statistically significant | 统计显著 |
| > 0.05 and <= 0.10 | trend/exploratory | 趋势/探索性 |
| > 0.10 or missing | not robust | 稳健性不足 |

Effect-size interpretation should be method-specific. Do not compare LDA score, MaAsLin2 coefficient, and DESeq2 log2FoldChange as if they are identical.
