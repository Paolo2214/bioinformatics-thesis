#!/bin/bash
#SBATCH --job-name=top20_ogs
#SBATCH --output=top100_ogs_%j.out
#SBATCH --error=top100_ogs_%j.err
#SBATCH --time=00:10:00
#SBATCH --mem=1G
#SBATCH --cpus-per-task=1
#SBATCH --chdir=/home/common/PurdyLab/paolo/ortholog/data/coinfinderoutput/all_gamma_1_90

outdir="/home/common/PurdyLab/paolo/ortholog/data/associations/all_gamma_1_90_100"
mkdir -p "$outdir"

for og in OG0000318 OG0002894 OG0004932 OG0000954 OG0000104 OG0002845 OG0002853; do
  {
    head -n 1 selected_7ogs_pairs.tsv
    awk -v og="$og" 'NR>1 && ($1==og || $2==og)' selected_7ogs_pairs.tsv | sort -k3,3g | head -n 100
  } > "${outdir}/${og}_top100.tsv"
done
