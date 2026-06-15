# Example Cases

## Example 1: DESeq2 drug intervention

Input excerpt:

| taxon | log2FoldChange | pvalue | padj |
|---|---:|---:|---:|
| s__Akkermansia_muciniphila | 1.23 | 0.0008 | 0.01 |

Context: drug treatment is hypothesized to improve gut barrier function and reduce inflammation.

Output style:

| Taxon / 物种 | Change / 变化 | Fit / 契合度 | Evidence level / 证据等级 | Interpretation / 解释 |
|---|---|---|---|---|
| Akkermansia muciniphila | Up in treatment / 药物组升高 | moderately concordant / 中等一致 | moderate / 中等 | The increase is compatible with a barrier-improvement hypothesis, but causal interpretation requires validation. / 该菌升高与肠屏障改善假设相容，但不能仅凭差异丰度证明因果机制。 |

## Example 2: MaAsLin2 exploratory result

Input excerpt:

| feature | metadata | value | coef | pval | qval |
|---|---|---|---:|---:|---:|
| g__Bacteroides | treatment | drug | -0.42 | 0.03 | 0.12 |

Output style:

- Classification: insufficient evidence / 证据不足
- Reason: genus-level result, q-value above 0.10, and species-level function cannot be inferred.
- Interpretation: This is an exploratory signal only. It may suggest a community shift within Bacteroides, but the direction and functional meaning require species-level confirmation and contrast verification.

## Example 3: conflicting evidence

If the user result shows a taxon increasing after an anti-inflammatory treatment but the provided literature summary repeatedly reports that the same taxon expands in inflammatory disease models:

- Classification: conflicting / 证据冲突
- Explain possible reconciliation:
  - different host or disease model
  - early vs late time point
  - direct drug effect vs host-mediated effect
  - strain-level differences
  - reversed contrast or compositional artifact
- Recommend targeted validation and review of contrast direction.
