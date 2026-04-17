#!/usr/bin/env python3

from pathlib import Path
import pandas as pd

# file paths
mapped_dir = Path("/home/common/PurdyLab/paolo/ortholog/data/associations/all_gamma_1_90_100/other_ogs/mapped_to_proteins")
mapping_file = Path("/home/common/PurdyLab/paolo/ortholog/data/vibrio.cholerae_map/vibrio.cholerae_map_filtered.csv")
output_dir = mapped_dir / "mapped_with_annotations"

output_dir.mkdir(parents=True, exist_ok=True)

# protein annotation map
map_df = pd.read_csv(mapping_file, dtype=str).fillna("")
map_df.columns = map_df.columns.str.strip()

# Standardize columns
expected_cols = ["Name", "Symbol", "Protein accession", "Locus tag"]
missing = [c for c in expected_cols if c not in map_df.columns]
if missing:
    raise ValueError(f"Missing expected columns in mapping file: {missing}")

name_map = dict(zip(map_df["Protein accession"], map_df["Name"]))
symbol_map = dict(zip(map_df["Protein accession"], map_df["Symbol"]))
locus_map = dict(zip(map_df["Protein accession"], map_df["Locus tag"]))

def split_proteins(protein_string: str):
    """Split comma-separated protein accessions into a clean list."""
    if pd.isna(protein_string) or not str(protein_string).strip():
        return []
    return [p.strip() for p in str(protein_string).split(",") if p.strip()]

def unique_preserve_order(items):
    seen = set()
    out = []
    for x in items:
        if x and x not in seen:
            seen.add(x)
            out.append(x)
    return out

def annotate_protein_list(protein_string: str):
    proteins = split_proteins(protein_string)

    names = unique_preserve_order([name_map.get(p, "") for p in proteins])
    symbols = unique_preserve_order([symbol_map.get(p, "") for p in proteins])
    loci = unique_preserve_order([locus_map.get(p, "") for p in proteins])

    return pd.Series({
        "Name": "; ".join(names),
        "Symbol": "; ".join(symbols),
        "Locus tag": "; ".join(loci),
    })

input_files = sorted(mapped_dir.glob("*_with_proteins.tsv"))

if not input_files:
    print(f"No *_with_proteins.tsv files found in {mapped_dir}")

for infile in input_files:
    df = pd.read_csv(infile, sep="\t", dtype=str).fillna("")
    df.columns = df.columns.str.strip()

    if "Orthogroup" not in df.columns or "vibrio.cholerae" not in df.columns:
        print(f"Skipping {infile.name}: missing required columns.")
        continue

    annotations = df["vibrio.cholerae"].apply(annotate_protein_list)
    out_df = pd.concat([df, annotations], axis=1)

    outfile = output_dir / infile.name.replace("_with_proteins.tsv", "_with_annotations.tsv")
    out_df.to_csv(outfile, sep="\t", index=False)

    print(f"Saved: {outfile}")

