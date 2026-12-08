# Long-Read Genomics & Population Genetics

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)
![HPC](https://img.shields.io/badge/HPC-SLURM-blue)
![Genomics](https://img.shields.io/badge/Genomics-PacBio_HiFi-purple)

Computational workflows for long-read variant discovery, population genomics and statistical genetics, integrating PacBio HiFi sequencing, public human genomic datasets and controlled simulations.

The project encompasses genomic variant discovery, population structure analysis, genetic association testing and multisample structural variant genotyping.

## Computational Workflow

```mermaid
flowchart TD
    A[PacBio HiFi reads] --> B[Reference alignment]
    B --> C[Small and structural variant calling]
    C --> D[VCF filtering and IGV inspection]
    E[1000 Genomes data] --> F[Population quality control]
    F --> G[LD pruning and PCA]
    G --> H[GWAS and mixed models]
    I[Synthetic long reads] --> J[Reference alignment]
    J --> K[Sniffles2 SV calling]
    K --> L[Multisample genotyping]
    D --> M[Genomic variation analysis]
    H --> M
    L --> M
```

## Objectives

- Process and align PacBio HiFi sequencing reads.
- Detect, filter and interpret genomic variants.
- Perform population-level quality control.
- Investigate genetic diversity and population structure.
- Perform genetic association analysis.
- Explore genetic relatedness and mixed models.
- Perform multisample structural variant calling.
- Develop reproducible bioinformatics workflows.

## Repository structure

| Directory | Description |
|---|---|
| Variant_calling | Long-read mapping, SNP, indel and SV calling |
| Population_genetics | Population and statistical genetics |
| Multisample_SV | Synthetic long-read simulation and joint SV calling |

## 1. Long-read variant calling

Workflow:

1. Extract a 5 Mb reference region and associated reads.
2. Align PacBio HiFi reads using minimap2.
3. Sort and index BAM files using SAMtools.
4. Evaluate alignment quality and sequencing coverage.
5. Call SNPs and indels using BCFtools.
6. Filter variants by quality, depth and allele balance.
7. Normalize variants.
8. Inspect variants visually using IGV.
9. Detect structural variants using Sniffles2.

The original research data are not included.

## 2. Population genetics

Analyses performed:

- Allele frequency estimation
- Missing genotype assessment
- Observed and expected heterozygosity
- Hardy-Weinberg equilibrium
- Population differentiation (FST)
- Linkage disequilibrium (LD)
- LD pruning
- Principal component analysis (PCA)

### Public dataset

1000 Genomes Project Phase 3, chromosome 22,
GRCh37 reference coordinates 20-25 Mb.

Three populations were selected:

| Population | Individuals |
|---|---:|
| CEU | 99 |
| CHB | 103 |
| YRI | 108 |
| Total | 310 |

### Quality control results

| Analysis stage | Variants |
|---|---:|
| Initial biallelic SNPs | 139771 |
| After MAF and missingness filtering | 14758 |
| After population-specific HWE filtering | 14289 |
| After LD pruning | 1322 |

PCA was used to investigate population structure.

## 3. Statistical genetics

Quantitative and binary phenotypes were simulated
using real genotype data for educational purposes.

Analyses included:

- Linear regression
- Logistic regression
- GWAS with and without population structure correction
- Manhattan plots
- Quantile-quantile plots
- Genomic inflation factor
- Polygenic risk scores (PRS)
- KING kinship estimation
- Genomic relationship matrix (GRM)
- Linear mixed models using GEMMA

### Quantitative GWAS results

| Model | Genomic inflation factor |
|---|---:|
| Uncorrected GWAS | 28.025 |
| PCA-corrected GWAS | 1.069 |
| GEMMA mixed model | 1.198 |

These simulations demonstrate the importance of
accounting for population structure and relatedness
in genetic association studies.

The phenotypes and PRS weights are simulated.
They do not represent actual clinical outcomes.

## 4. Multisample structural variation

A synthetic 100 kb reference genome was generated.

Three diploid individuals were simulated with
400 error-free long reads per individual.

Structural variants were detected using Sniffles2
and combined into a multisample VCF.

| Variant | Sample A | Sample B | Sample C | AF |
|---|---|---|---|---:|
| Deletion | 0/1 | 1/1 | 0/0 | 0.500 |
| Insertion | 0/0 | 0/0 | 0/1 | 0.167 |

The joint calling workflow recovered the expected
genotypes in this simplified simulation.

## Software and tools

- minimap2
- SAMtools
- BCFtools
- Sniffles2
- VCFtools
- PLINK2
- GEMMA
- IGV
- Python
- NumPy
- pandas
- Matplotlib
- Bash
- SLURM
- Git and GitHub

## Limitations

This repository documents educational analyses,
not a validated production pipeline.

The population analysis uses a limited genomic region.
Genome-wide data would be required for robust
population structure and relatedness estimation.

Simulated phenotypes and structural variants are
used to demonstrate computational methods.

Quality control thresholds are illustrative and
should be adapted to each dataset.

SLURM scripts require adaptation to the local
computing environment.

Some workflow steps were executed interactively
and are not yet included as standalone scripts.

## Data availability

Public genotype data were obtained from the
1000 Genomes Project.

Synthetic datasets can be regenerated using
the corresponding simulation scripts.

Raw sequencing data and unpublished research
datasets are not distributed in this repository.


## Computational Environment

Install the proposed software environment using Conda and Bioconda:

```bash
conda env create -f environment.yml
conda activate population-genomics
```

IGV is installed separately. SLURM is required for HPC job submission.
The environment specification has not yet been tested across platforms.

## Genotype Imputation and Statistical Haplotype Phasing

Reference-based imputation and statistical phasing using Beagle 5.5 and publicly available chromosome 22 data from the 1000 Genomes Project.

### Key results

- 80 reference individuals and 19 target individuals.
- 956 masked SNPs successfully imputed.
- Overall genotype concordance: 94.04%.
- Non-reference genotype concordance: 88.90%.
- Mean empirical dosage R²: 0.7866.
- Statistical phasing switch error rate: 4.45%.

The analysis includes allele-frequency-dependent imputation evaluation, empirical dosage validation, haplotype reconstruction and five scientific visualizations.

[Explore the imputation and phasing workflow](imputation_and_phasing/README.md)
