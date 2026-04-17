#!/bin/bash
#SBATCH --job-name=collect_fastas
#SBATCH --output=collect_fastas.out
#SBATCH --error=collect_fastas.err
#SBATCH --time=01:00:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G

cd /home/common/PurdyLab/paolo/ortholog/data/all_gamma

mkdir -p gamma_proteins gamma_genomes_flat

tail -n +2 metadata/all_gamma_refseqids_and_name.tsv | \
while IFS=$'\t' read -r acc paired org
do
    safe_org=$(echo "$org" | tr ' ' '_' | sed 's/[^A-Za-z0-9_.-]//g')

    faa="gamma_genomes/ncbi_dataset/data/$acc/protein.faa"
    fna=$(find "gamma_genomes/ncbi_dataset/data/$acc" -maxdepth 1 -name "*_genomic.fna" | head -n 1)

    if [ -f "$faa" ]; then
        cp "$faa" "gamma_proteins/${safe_org}_${acc}.faa"
    fi

    if [ -n "$fna" ]; then
        cp "$fna" "gamma_genomes_flat/${safe_org}_${acc}.fna"
    fi
done
