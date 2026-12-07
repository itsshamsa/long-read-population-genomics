#!/bin/bash
#SBATCH --job-name=HiFi_mapping
#SBATCH --cpus-per-task=10
#SBATCH --time=01:00:00
#SBATCH --output=mapping_%j.out
#SBATCH --error=mapping_%j.err

set -euo pipefail

cd "$SLURM_SUBMIT_DIR"

minimap2 -ax map-hifi -t 7 --cs --eqx \
    reference_5Mb.fasta reads_5Mb.fastq.gz \
    | samtools sort -@ 2 -o mapped_5Mb.bam -

samtools index mapped_5Mb.bam

echo "Mapping completed successfully"
