import pandas as pd

df = pd.read_csv("vibrio.cholerae_map.tsv", sep="\t", dtype=str)

keep = ["Name", "Symbol", "Protein accession", "Locus tag"]
df2 = df[keep]

df2.to_csv("vibrio.cholerae_map_filtered.csv", index=False)
