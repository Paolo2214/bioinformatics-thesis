#!/bin/bash

cd /home/common/PurdyLab/paolo/ortholog/data/associations/all_gamma_1_90_100

mkdir -p other_ogs

for og in OG0000318 OG0002894 OG0004932 OG0000954 OG0000104 OG0002845 OG0002853; do
  awk -v og="$og" 'NR>1 {
    if ($1==og) print $2
    else if ($2==og) print $1
  }' "${og}_top100.tsv" | sort -u | tee "other_ogs/${og}_other_ogs.txt" >> other_ogs/all_other_ogs.txt
done

sort -u other_ogs/all_other_ogs.txt -o other_ogs/all_other_ogs.txt

