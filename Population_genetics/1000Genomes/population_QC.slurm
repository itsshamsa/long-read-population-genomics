#!/bin/bash
#SBATCH --job-name=Human_QC
#SBATCH --cpus-per-task=4
#SBATCH --time=00:30:00
#SBATCH --output=QC_%j.out
#SBATCH --error=QC_%j.err

set -euo pipefail

cd "$SLURM_SUBMIT_DIR"

plink2 \
    --pfile human_population \
    --maf 0.05 \
    --geno 0.02 \
    --mind 0.02 \
    --make-pgen \
    --threads 4 \
    --memory 2048 \
    --out human_QC

echo "Quality control completed"
