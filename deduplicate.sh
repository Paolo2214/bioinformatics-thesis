#!/bin/bash
set -euo pipefail

core_dir="/home/common/PurdyLab/paolo/ortholog/data/core_alpha/core_alpha_proteins"
assign_dir="/home/common/PurdyLab/paolo/ortholog/data/all_alpha/alpha_proteins"
new_dir="/home/common/PurdyLab/paolo/ortholog/data/all_alpha/alpha_proteins_add"

mkdir -p "$new_dir"

for f in "$assign_dir"/*.faa; do
    bn=$(basename "$f")
    if [ ! -e "$core_dir/$bn" ]; then
        cp "$f" "$new_dir/"
    fi
done

