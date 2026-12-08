# Genotype Imputation and Statistical Haplotype Phasing

## Overview

A reference-based genotype imputation and statistical haplotype phasing training workflow using chromosome 22 data from the 1000 Genomes Project.

The workflow evaluates genotype prediction accuracy, allele-frequency-dependent imputation performance, dosage correlation and haplotype reconstruction accuracy.

## Dataset

- Population: CEU
- Genomic region: chromosome 22, 20–22 Mb
- Reference individuals: 80
- Target individuals: 19
- Reference haplotypes: 160
- Informative biallelic SNPs: 4,780
- Reference MAF threshold: 1%
- Randomly masked markers: 20% (956 SNPs)

## Software

- BCFtools 1.21
- Beagle 5.5
- Python 3
- NumPy 2.2.4
- Matplotlib

## Workflow

```mermaid
flowchart TD
    A[1000 Genomes VCF] --> B[Population and region selection]
    B --> C[Reference and target cohorts]
    C --> D[Reference MAF filtering]
    D --> E[Random marker masking]
    E --> F[Beagle imputation]
    F --> G[Genotype concordance]
    F --> H[Dosage accuracy]
    F --> I[MAF-dependent evaluation]
    D --> J[Remove target phase information]
    J --> K[Beagle statistical phasing]
    K --> L[Switch error rate]
```

## Imputation Results

| Metric | Result |
|---|---:|
| Recovered markers | 956/956 |
| Evaluated genotypes | 18,164 |
| Overall genotype concordance | 94.04% |
| Non-reference concordance | 88.90% |
| Mean estimated DR2 | 0.7743 |
| Mean empirical dosage R² | 0.7866 |
| Correlation between estimated and empirical quality | 0.7410 |

Empirical dosage correlation was calculable for 812 of the 956 imputed SNPs.

### Genotype Concordance by Allele Frequency

![Genotype concordance](figures/imputation_concordance.png)

### Frequency-Dependent Imputation Quality

![DR2 by MAF](figures/imputation_DR2_by_MAF.png)

### Distribution of Imputation Quality

![DR2 distribution](figures/imputation_DR2_distribution.png)

### Estimated versus Empirical Dosage Accuracy

![Dosage accuracy](figures/imputation_dosage_accuracy.png)

## Statistical Phasing Results

| Metric | Result |
|---|---:|
| Target individuals | 19 |
| Phased markers | 4,780 |
| Informative heterozygous sites | 21,654 |
| Evaluated phase transitions | 21,635 |
| Switch errors | 962 |
| Discordant genotypes | 0 |
| Overall switch error rate | 4.4465% |

![Phasing accuracy](figures/phasing_switch_error.png)

## Key Observations

- Overall genotype concordance can obscure reduced accuracy at low-frequency variants.
- Estimated imputation quality increased with reference minor allele frequency.
- Software-estimated dosage quality was positively correlated with empirical dosage accuracy.
- Correct genotype reconstruction does not necessarily imply correct haplotype reconstruction.

## Limitations

This workflow represents a small-scale educational benchmark rather than a production-scale validation.

- Small, ancestry-matched reference and target cohorts.
- Random marker masking rather than realistic genotyping-array coverage.
- No explicit genetic recombination map.
- Relatedness between individuals was not screened.
- Existing target phase information was retained during the imputation experiment.
- Published statistical haplotypes were used as the phasing benchmark rather than independently validated biological phase.
- Empirical dosage correlations were estimated using only 19 target individuals.

## Data Source

Publicly available 1000 Genomes Project Phase 3 chromosome 22 genotype data.

Raw genomic datasets are not included in this repository.
