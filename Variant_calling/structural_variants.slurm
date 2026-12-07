#!/bin/bash
#SBATCH --job-name=SV_calling
#SBATCH --cpus-per-task=4
#SBATCH --time=01:00:00
#SBATCH --output=SV_%j.out
#SBATCH --error=SV_%j.err

set -euo pipefail

cd "$SLURM_SUBMIT_DIR"

sniffles \
    --input mapped_5Mb.bam \
    --reference reference_5Mb.fasta \
    --vcf structural_variants.vcf.gz \
    --snf sample.snf \
    --threads 4 \
    --minsvlen 50

echo "Structural variant calling completed"
