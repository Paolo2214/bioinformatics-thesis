#!/bin/bash
#SBATCH -p cpu-q
#SBATCH -n 4
#SBATCH --mem=4G
#SBATCH --time=00:30:00
#SBATCH --job-name=coin_pseudo
#SBATCH --output=/home/common/PurdyLab/paolo/ortholog/data/coinfinderoutput/all_gamma_pseudo/all_gamma_pseudo_test_%j.out
#SBATCH --error=/home/common/PurdyLab/paolo/ortholog/data/coinfinderoutput/all_gamma_pseudo/all_gamma_pseudo_test_%j.err

set -eo pipefail

cd /home/common/PurdyLab/paolo/ortholog/data

mkdir -p coinfinderoutput/all_gamma_pseudo

eval "$(conda shell.bash hook)"
set +u
conda activate coinfinder-env
set -u

coinfinder \
  -i coinfinder_input/pseudo_random_input/pseudo_random_7ogs.tsv \
  -p gamma_proteomes/OrthoFinder/Results_Mar08/Species_Tree/SpeciesTree_rooted.txt \
  -o coinfinderoutput/all_gamma_pseudo/ \
  -m \
  -a \
  -g \
  -x 4 \
  -E
