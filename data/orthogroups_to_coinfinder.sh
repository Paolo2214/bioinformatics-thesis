#!/usr/bin/env bash
# ./orthogroups_to_coinfinder.sh Orthogroups.tsv > coinfinder_input.tsv

awk -F'\t' '
NR==1 {
  for (i=2; i<=NF; i++) genomes[i]=$i
  next
}
{
  og=$1
  for (i=2; i<=NF; i++) {
    if ($i != "") {
      split($i, prots, ", ")
      for (p in prots)
        print og "\t" genomes[i]
    }
  }
}
' "$1"
