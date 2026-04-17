#!/bin/bash
#SBATCH -p cpu-q
#SBATCH -n 1
#SBATCH --mem=8G
#SBATCH --time=02:00:00
#SBATCH --job-name=rehydrate_beta
#SBATCH --output=logs/rehydrate_%j.out
#SBATCH --error=logs/rehydrate_%j.err

mkdir -p logs

eval "$(conda shell.bash hook)"
conda activate ncbi-datasets

cd /home/common/PurdyLab/paolo/ortholog/data/all_beta/beta_genomes
datasets rehydrate --directory .
