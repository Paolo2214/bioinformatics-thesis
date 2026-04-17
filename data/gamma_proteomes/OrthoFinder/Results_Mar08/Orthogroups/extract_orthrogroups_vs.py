#!/usr/bin/env python3

import pandas as pd

input_file = "Orthogroups.tsv"
output_file = "Orthogroups_vibrio_cholerae.tsv"

df = pd.read_csv(input_file, sep="\t", dtype=str)
df.columns = df.columns.str.strip()

df2 = df[["Orthogroup", "vibrio.cholerae"]]
df2.to_csv(output_file, sep="\t", index=False)

print(f"Saved {output_file}")
print(df2.head())
