#!/bin/bash

cd /home/common/PurdyLab/paolo/ortholog/data/associations/all_gamma_1_90_100/other_ogs

comm -12 <(sort OG0000954_other_ogs.txt) <(sort OG0000104_other_ogs.txt) > OG0000954_OG0000104_intersection.txt

comm -12 <(sort OG0002894_other_ogs.txt) <(sort OG0004932_other_ogs.txt) > OG0002894_OG0004932_intersection.txt

comm -12 <(sort OG0002845_other_ogs.txt) <(sort OG0002853_other_ogs.txt) > OG0002845_OG0002853_intersection.txt

echo "Intersection files created."
