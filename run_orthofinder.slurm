#!/bin/bash
#SBATCH -p cpu-q
#SBATCH -n 32
#SBATCH --mem=256G
#SBATCH --time=48:00:00
#SBATCH --job-name=orthofinder_run_beta_real

#SBATCH --output=logs/orthofinder_%j.out    
#SBATCH --error=logs/orthofinder_%j.err      

mkdir -p logs

eval "$(conda shell.bash hook)"
conda activate orthofinder_env

orthofinder \
    -f ./data/core_beta/core_beta_proteins\
    -t 32 \
    -M msa \
    -a 4 \
    -I 2.5 \
    -y
