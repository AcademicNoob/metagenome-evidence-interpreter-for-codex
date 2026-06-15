# Caveats

Include relevant caveats in every interpretation report.

## Statistical caveats

- Relative abundance changes do not necessarily equal absolute abundance changes.
- Low-abundance taxa can show large fold changes that are unstable.
- FDR/q value should be prioritized over nominal p value.
- Different methods have different assumptions; DESeq2, MaAsLin2, LEfSe, ANCOM-BC, and ALDEx2 effect sizes are not directly interchangeable.
- Compositionality can create apparent increases when other taxa decrease.
- Batch effects, cage effects, diet, age, sex, antibiotics, sequencing depth, and DNA extraction can confound results.

## Biological caveats

- Drug effects may be direct antimicrobial effects or indirect host-environment effects.
- Species-level functions may differ by strain.
- Genus/family-level changes should not be interpreted as precise species functions.
- A microbe can be beneficial in one disease context and detrimental in another.
- Association with a phenotype does not prove the microbe drives the phenotype.
- Fecal microbiome may not reflect mucosal communities.

## Evidence caveats

- Literature from a different host, disease model, sample site, or intervention class should be treated as indirect.
- Public database annotations may not imply active function in the current sample.
- Prior experiments may not be comparable if contrast direction, timing, or analysis method differs.
- Absence from a background database is not evidence of no biological role.

## Recommended validation

Choose validation based on the claim:

| Claim type | Suggested validation |
|---|---|
| Taxon abundance | qPCR, ddPCR, culture, targeted metagenomic assay |
| Absolute microbial load | spike-in, flow cytometry, total 16S/qPCR |
| Functional pathway | metagenomic pathway profiling, metatranscriptomics, metabolomics, targeted enzymes |
| SCFA-related claim | acetate/propionate/butyrate measurement |
| Bile acid mechanism | targeted bile acid panel, bile salt hydrolase genes |
| Barrier function | FITC-dextran, tight junction proteins, mucin staining |
| Inflammation | cytokines, histology, immune cell profiling |
| Causality | gnotobiotic model, FMT, isolate supplementation, antibiotic depletion/rescue |
