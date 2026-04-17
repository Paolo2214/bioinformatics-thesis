#!/bin/bash

input="filtered_1_90_all_gamma_coinfinder_input.tsv"
output="pseudo_random_input/pseudo_random_7ogs.tsv"

awk 'BEGIN {
  keep["OG0000328"]; keep["OG0002911"]; keep["OG0004915"];
  keep["OG0000976"]; keep["OG0000121"]; keep["OG0002828"];
  keep["OG0002876"];
}
$1 in keep' "$input" > "$output"

