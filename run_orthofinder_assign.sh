#!/bin/bash
#SBATCH -p cpu-q
#SBATCH -N 1
#SBATCH -n 32
#SBATCH --mem=384G
#SBATCH --time=7-00:00:00
#SBATCH --job-name=orthofinder_assign
#SBATCH --output=logs/orthofinder_assign_%j.out
#SBATCH --error=logs/orthofinder_assign_%j.err

cd /home/common/PurdyLab/paolo/ortholog
mkdir -p logs

eval "$(conda shell.bash hook)"
conda activate orthofinder_env

orthofinder \
    --assign ./data/all_alpha/alpha_proteins_add \
    --core ./data/core_alpha/core_alpha_proteins/OrthoFinder/Results_Mar22_1 \
    -t 32 \
    -a 4 \
    -M msa \
    -A famsa \
    -T fasttree \
    -I 2.5 \
    -y
