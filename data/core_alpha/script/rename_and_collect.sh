#!/bin/bash
#SBATCH --job-name=collect_core_alpha_fastas
#SBATCH --output=collect_core_alpha_fastas.out
#SBATCH --error=collect_core_alpha_fastas.err
#SBATCH --time=01:00:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G

set -euo pipefail

BASE_DIR="/home/common/PurdyLab/paolo/ortholog/data/core_alpha"
DATA_DIR="$BASE_DIR/data"

PROTEIN_DIR="$BASE_DIR/core_alpha_proteins"
GENOME_DIR="$BASE_DIR/core_alpha_genomes_flat"

mkdir -p "$PROTEIN_DIR" "$GENOME_DIR"

for genome_subdir in "$DATA_DIR"/GCF_*; do
    [ -d "$genome_subdir" ] || continue

    acc=$(basename "$genome_subdir")

    org_name=$(awk -F '\t' -v acc="$acc" '
        NR > 1 && $6 == acc { print $1; exit }
    ' "$DATA_DIR/data_summary.tsv")

    if [ -z "${org_name:-}" ]; then
        org_name=$(grep -F "$acc" "$DATA_DIR/data_summary.tsv" | head -n 1 | cut -f1)
    fi

    if [ -z "${org_name:-}" ]; then
        echo "Could not find organism name for $acc, using accession only" >&2
        safe_org="$acc"
    else
        safe_org=$(echo "$org_name" | tr ' ' '_' | sed 's/[^A-Za-z0-9_.-]//g')
    fi

    faa="$genome_subdir/protein.faa"
    fna=$(find "$genome_subdir" -maxdepth 1 -name "*_genomic.fna" | head -n 1)

    if [ -f "$faa" ]; then
        cp "$faa" "$PROTEIN_DIR/${safe_org}_${acc}.faa"
    else
        echo "Missing protein.faa for $acc" >&2
    fi

    if [ -n "${fna:-}" ] && [ -f "$fna" ]; then
        cp "$fna" "$GENOME_DIR/${safe_org}_${acc}.fna"
    else
        echo "Missing genomic.fna for $acc" >&2
    fi
done
