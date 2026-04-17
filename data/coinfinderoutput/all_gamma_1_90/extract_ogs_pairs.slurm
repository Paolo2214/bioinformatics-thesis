#!/bin/bash
#SBATCH --job-name=extract_ogs
#SBATCH --output=extract_ogs_%j.out
#SBATCH --error=extract_ogs_%j.err
#SBATCH --time=00:10:00
#SBATCH --mem=4G
#SBATCH --cpus-per-task=1
#SBATCH --chdir=/home/common/PurdyLab/paolo/ortholog/data/coinfinderoutput/all_gamma_1_90

awk 'NR==1 ||
     $1=="OG0000318" || $1=="OG0002894" || $1=="OG0004932" || $1=="OG0000954" || $1=="OG0000104" || $1=="OG0002845" || $1=="OG0002853" ||
     $2=="OG0000318" || $2=="OG0002894" || $2=="OG0004932" || $2=="OG0000954" || $2=="OG0000104" || $2=="OG0002845" || $2=="OG0002853"' \
_pairs.tsv > selected_7ogs_pairs.tsv
