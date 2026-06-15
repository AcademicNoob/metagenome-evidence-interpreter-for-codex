# Output Template

Use this bilingual structure by default when the user asks for a report or table.

## 1. Executive summary / 总体结论

Write 1-3 paragraphs:

- Overall consistency with the intervention mechanism / 与干预机制的总体契合度
- Most important concordant taxa / 最值得关注的一致性物种
- Conflicting or uncertain taxa / 冲突或不确定信号
- Main limitations / 主要限制

## 2. Bilingual evidence table / 中英双语证据表

| Taxon / 物种或分类单元 | Change / 变化 | Statistics / 统计 | Background evidence / 背景证据 | Fit / 契合度 | Evidence level / 证据等级 | Interpretation / 解释 | Caveats / 注意事项 | Validation / 验证建议 |
|---|---|---|---|---|---|---|---|---|
| {taxon} | Up in treatment / 药物组升高 | log2FC={x}; FDR={q} | {known biology and sources} | moderately concordant / 中等一致 | moderate / 中等 | {brief bilingual explanation} | {main caveat} | {assay} |

Keep table cells concise. Put detailed explanations below the table.

## 3. Per-taxon interpretation / 逐物种解释

For each priority taxon:

### {taxon}

**Observed result / 实验结果**
- Direction / 方向: 
- Effect size / 效应量: 
- Significance / 显著性: 
- Method / 方法: 
- Contrast caveat / 对比方向注意事项: 

**Background knowledge / 背景知识**
- Ecology/function / 生态位或功能: 
- Disease/intervention evidence / 疾病或干预证据: 
- Source / 来源: 

**Fit assessment / 契合度判断**
- Class / 分类: strongly concordant / moderately concordant / weakly concordant / conflicting / insufficient evidence
- Reason / 理由: 

**Mechanistic hypothesis / 潜在机制假设**
- 

**Caveats / 注意事项**
- 

**Suggested validation / 建议验证**
- 

## 4. Cross-taxon pattern / 横向模式总结

Summarize guild-level patterns when justified:

- SCFA producers / 短链脂肪酸相关菌
- Mucin-associated taxa / 黏液层相关菌
- Bile-acid-related taxa / 胆汁酸相关菌
- Pathobionts or inflammation-associated taxa / 条件致病菌或炎症相关菌
- Oral-origin or contamination-sensitive taxa / 口腔来源或污染敏感菌

Do not create guild patterns if only one weak taxon supports the claim.

## 5. Follow-up analysis / 后续分析建议

List practical next steps:

1. Confirm contrast direction and q-value thresholds.
2. Validate key taxa by qPCR/ddPCR or absolute abundance methods.
3. Compare against prior internal experiments.
4. Add functional evidence from pathway profiling/metabolomics/metatranscriptomics.
5. Test causal hypotheses if needed.
