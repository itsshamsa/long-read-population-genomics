#!/bin/bash
#SBATCH --job-name=1000G_extract
#SBATCH --cpus-per-task=4
#SBATCH --time=00:30:00
#SBATCH --output=extract_%j.out
#SBATCH --error=extract_%j.err

set -euo pipefail

cd "$SLURM_SUBMIT_DIR"

VCF=ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz

bcftools view \
    -r 22:20000001-25000000 \
    -S selected_samples.txt \
    -m2 -M2 \
    -v snps \
    --threads 3 \
    -Oz \
    -o human_population.vcf.gz \
    "$VCF"

bcftools index human_population.vcf.gz

echo "Extraction completed successfully"
