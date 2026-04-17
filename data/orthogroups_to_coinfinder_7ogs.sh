#!/usr/bin/env bash

INPUT="$1"
OUTPUT_DIR="/home/common/PurdyLab/paolo/ortholog/data/coinfinder_input"
OUTPUT_FILE="$OUTPUT_DIR/all_beta_coinfinder_input_7ogs.tsv"

mkdir -p "$OUTPUT_DIR"

awk -F'\t' '
BEGIN {
  keep["OG0002673"]=1
  keep["OG0050955"]=1
  keep["OG0004431"]=1
  keep["OG0005453"]=1
  keep["OG0008528"]=1
  keep["OG0000809"]=1
  keep["OG0004552"]=1
}
NR==1 {
  for (i=2; i<=NF; i++) genomes[i]=$i
  next
}
($1 in keep) {
  og=$1
  for (i=2; i<=NF; i++) {
    if ($i != "") {
      print og "\t" genomes[i]
    }
  }
}
' "$INPUT" > "$OUTPUT_FILE"

