# Evidence Rubric

Use this rubric to classify whether the observed taxon change fits the intervention mechanism and external evidence.

## Concordance classes

| Class | Chinese | Use when |
|---|---|---|
| strongly concordant | 强一致 | Same/similar model and intervention evidence supports the same direction; taxon annotation is reliable; statistics are strong; mechanism is plausible. |
| moderately concordant | 中等一致 | Known biology and related literature support the direction, but model, sample type, intervention, or taxonomic rank is not fully matched. |
| weakly concordant | 弱一致 | Only indirect mechanism or broad ecological evidence supports the direction; evidence is hypothesis-generating. |
| conflicting | 证据冲突 | Observed direction is opposite to relevant prior evidence or expected mechanism; explain possible reasons. |
| insufficient evidence | 证据不足 | Background knowledge is absent, taxon is poorly resolved, signal is statistically weak, or context is too different. |

## Evidence strength modifiers

Upgrade confidence when:

- FDR/q value is significant and effect size is meaningful.
- The taxon is resolved at species level with a stable name.
- Similar direction appears across methods, cohorts, time points, or omics layers.
- Evidence comes from the same disease model, host species, sample type, and intervention class.
- The taxon belongs to a functional guild matching the mechanism, such as SCFA producers, bile acid transformers, mucin degraders, sulfate reducers, pathobionts, or oral-origin taxa.

Downgrade confidence when:

- Only p value is significant but FDR/q value is not.
- The result is genus/family-level and the claimed function is species/strain-specific.
- The taxon is low abundance, rare, uncultured, MAG-only, or `sp.` without clear identity.
- Relative abundance is used without absolute load validation.
- Prior evidence comes from a different host, disease, sample site, or intervention type.
- The direction depends on an unclear contrast/reference level.
- Results are based on one time point without baseline adjustment.

## Final judgment format

For each taxon, assign:

- `fit_to_mechanism`: strong / moderate / weak / conflicting / unclear
- `external_evidence`: supportive / mixed / conflicting / absent
- `overall_evidence_level`: high / moderate / low / insufficient
- `interpretation_label`: strongly concordant / moderately concordant / weakly concordant / conflicting / insufficient evidence

## Required explanation pattern

Always include one concise reason for the assigned label:

> Because the taxon increased in the treatment group, has reported associations with barrier function and metabolic improvement, and the intervention hypothesis is anti-inflammatory, this result is moderately concordant. However, the evidence is downgraded because the result is genus-level and FDR is 0.08.

Chinese equivalent:

> 该菌在药物组升高，既往资料提示其与屏障功能和代谢改善相关，且与抗炎机制假设相容，因此判定为中等一致；但由于结果仅为属水平且 FDR 为 0.08，证据等级需要下调。
