#!/usr/bin/env python3

from pathlib import Path
import pandas as pd

# paths
og_lists_dir = Path("/home/common/PurdyLab/paolo/ortholog/data/associations/all_gamma_1_90_100/other_ogs")
orthogroups_file = Path("/home/common/PurdyLab/paolo/ortholog/data/gamma_proteomes/OrthoFinder/Results_Mar08/Orthogroups/Orthogroups_vibrio_cholerae.tsv")
output_dir = og_lists_dir / "mapped_to_proteins"

output_dir.mkdir(parents=True, exist_ok=True)

# include both types of files
og_list_files = [
    "OG0000104_other_ogs.txt",
    "OG0000318_other_ogs.txt",
    "OG0000954_other_ogs.txt",
    "OG0002894_other_ogs.txt",
    "OG0004932_other_ogs.txt",
    "OG0002845_other_ogs.txt",
    "OG0002853_other_ogs.txt",
    "OG0002845_OG0002853_intersection.txt",
    "OG0000954_OG0000104_intersection.txt",
    "OG0002894_OG0004932_intersection.txt",
]

orth = pd.read_csv(orthogroups_file, sep="\t", dtype=str)
orth.columns = orth.columns.str.strip()
orth = orth[["Orthogroup", "vibrio.cholerae"]].copy()
orth = orth.fillna("")

for fname in og_list_files:
    infile = og_lists_dir / fname

    if not infile.exists():
        print(f"Warning: {infile} not found, skipping.")
        continue

    ogs = pd.read_csv(infile, header=None, names=["Orthogroup"], dtype=str)

    merged = ogs.merge(orth, on="Orthogroup", how="left")
    merged["vibrio.cholerae"] = merged["vibrio.cholerae"].fillna("")

    if fname.endswith("_other_ogs.txt"):
        outname = fname.replace("_other_ogs.txt", "_with_proteins.tsv")
    elif fname.endswith("_intersection.txt"):
        outname = fname.replace("_intersection.txt", "_with_proteins.tsv")
    else:
        outname = fname + "_with_proteins.tsv"

    outfile = output_dir / outname
    merged.to_csv(outfile, sep="\t", index=False)

