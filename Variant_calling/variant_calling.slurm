#!/bin/bash
#SBATCH --job-name=Variant_call
#SBATCH --cpus-per-task=4
#SBATCH --time=01:00:00
#SBATCH --output=variants_%j.out
#SBATCH --error=variants_%j.err

set -euo pipefail

cd "$SLURM_SUBMIT_DIR"

bcftools mpileup \
    -f reference_5Mb.fasta \
    -q 20 \
    -Q 20 \
    -a FORMAT/DP,FORMAT/AD \
    -Ou mapped_5Mb.bam \
    | bcftools call -mv -Oz -o variants.raw.vcf.gz

bcftools index variants.raw.vcf.gz

echo "Variant calling completed successfully"
