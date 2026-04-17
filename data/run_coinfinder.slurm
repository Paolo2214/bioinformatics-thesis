#!/bin/bash
#SBATCH -p cpu-q
#SBATCH -n 16
#SBATCH --mem=2G
#SBATCH --time=4:00:00
#SBATCH --job-name=coin_all
#SBATCH --output=/home/common/PurdyLab/paolo/ortholog/data/coinfinderoutput/%x_%j.out
#SBATCH --error=/home/common/PurdyLab/paolo/ortholog/data/coinfinderoutput/%x_%j.err

cd /home/common/PurdyLab/paolo/ortholog/data

eval "$(conda shell.bash hook)"
conda activate coinfinder-env

RUN_NAME="all_only5_$(date +%Y%m%d_%H%M%S)"
OUTDIR="coinfinderoutput/${RUN_NAME}"

mkdir -p "$OUTDIR"

echo "Running Coinfinder in $OUTDIR"

coinfinder \
  -i coinfinder_input/all_only5.tsv \
  -p all_faa_nodup/OrthoFinder/Results_Mar03/Species_Tree/SpeciesTree_rooted.txt \
  -o "$OUTDIR/all" \
  -a \
  -n \
  -g \
  -x 16 \
  -E

