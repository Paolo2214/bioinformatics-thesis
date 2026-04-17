from pathlib import Path
import pandas as pd
import re

# Specify input path name
ORTHOGROUPS_TSV = "core_alpha/core_alpha_proteins/OrthoFinder/Results_Mar25_1/Orthogroups/Orthogroups.tsv"

protein_ids = [
    "WP_071178618.1",
    "WP_071178619.1",
    "WP_071178620.1",
    "WP_071178623.1",
    "WP_000378642.1",
    "WP_000354557.1",
    "WP_000874728.1"
]

##### Specify output names
ITOL_OUT_TXT = "itol_bpms/all_alpha7_itol_binary_presence_absence.txt"
MATRIX_OUT_TSV = "bpms/all_alpha7_bpm.tsv"

DATASET_LABEL = "Query protein orthogroup presence/absence"
DATASET_COLOR = "#ff0000"
FIELD_SHAPE = 2
FIELD_COLORS = ["#e41a1c", "#377eb8", "#4daf4a", "#984ea3", "#ff7f00", "#ffff33", "#a65628"]

VCHOL_COL = "vibrio.cholerae"

def normalize_id(x: str) -> str:
    return str(x).strip()

token_splitter = re.compile(r"\s*,\s*")

og = pd.read_csv(ORTHOGROUPS_TSV, sep="\t", dtype=str)
og.columns = [normalize_id(c) for c in og.columns]

if "Orthogroup" not in og.columns:
    raise ValueError("Expected a column named 'Orthogroup' in Orthogroups.tsv")

if VCHOL_COL not in og.columns:
    raise ValueError(
        f"Could not find V. cholerae column '{VCHOL_COL}'. "
        f"Available columns include: {og.columns[:10].tolist()} ... (and others)"
    )

species_cols = [c for c in og.columns if c != "Orthogroup"]

prot_to_ogs = {p: [] for p in protein_ids}

for _, row in og.iterrows():
    og_id = normalize_id(row["Orthogroup"])
    cell = row.get(VCHOL_COL, "")

    if pd.isna(cell) or normalize_id(cell) == "":
        continue

    members = [normalize_id(pid) for pid in token_splitter.split(normalize_id(cell)) if normalize_id(pid)]
    member_set = set(members)

    for p in protein_ids:
        if normalize_id(p) in member_set:
            prot_to_ogs[p].append(og_id)

not_found = {p: ogs for p, ogs in prot_to_ogs.items() if len(ogs) == 0}
multi_map = {p: ogs for p, ogs in prot_to_ogs.items() if len(ogs) > 1}

if not_found or multi_map:
    lines = []
    if not_found:
        lines.append(f"Proteins NOT found in '{VCHOL_COL}':")
        for p in sorted(not_found):
            lines.append(f"  - {p}")
    if multi_map:
        lines.append(f"\nProteins mapping to MULTIPLE orthogroups in '{VCHOL_COL}':")
        for p in sorted(multi_map):
            lines.append(f"  - {p}: {', '.join(multi_map[p])}")
    raise ValueError("\n".join(lines))

prot_to_unique_og = {p: prot_to_ogs[p][0] for p in protein_ids}
prot_to_unique_og = {p: prot_to_ogs[p][0] for p in protein_ids}

# print OG associated with each protein id
print("\nProtein -> Orthogroup mapping (anchored to vibrio.cholerae column):")
for p in protein_ids:
    print(f"{p}\t{prot_to_unique_og[p]}")

# target orthogroups = set of unique OGs hit by query proteins
target_ogs = sorted(set(prot_to_unique_og.values()))

sub = og.loc[og["Orthogroup"].isin(target_ogs), ["Orthogroup"] + species_cols].copy()

# Convert to binary matrix: 1 if non-empty cell, else 0
bin_mat = sub.copy()
for sp in species_cols:
    bin_mat[sp] = bin_mat[sp].apply(lambda x: 0 if pd.isna(x) or normalize_id(x) == "" else 1)

out_tsv_path = Path(MATRIX_OUT_TSV)
out_tsv_path.parent.mkdir(parents=True, exist_ok=True)

bin_mat_idx = bin_mat.set_index("Orthogroup")          # index = OGs, columns = species
species_x_og = bin_mat_idx.T                           # index = species, columns = OGs
species_x_og.index.name = "Species"                    # label the row index

species_x_og.to_csv(out_tsv_path, sep="\t")            # writes Species as first column

# rows: for each species, for each protein, value = presence of its unique OG in that species
og_presence = {
    normalize_id(row["Orthogroup"]): {sp: int(row[sp]) for sp in species_cols}
    for _, row in bin_mat.iterrows()
}

rows = []
for sp in species_cols:
    vals = [og_presence[prot_to_unique_og[p]][sp] for p in protein_ids]
    rows.append((sp, vals))

itol_path = Path(ITOL_OUT_TXT)
itol_path.parent.mkdir(parents=True, exist_ok=True)

with open(itol_path, "w") as f:
    f.write("DATASET_BINARY\n")
    f.write("SEPARATOR\tTAB\n\n")
    f.write(f"DATASET_LABEL\t{DATASET_LABEL}\n")
    f.write(f"COLOR\t{DATASET_COLOR}\n\n")
    f.write("FIELD_SHAPES\t" + "\t".join([str(FIELD_SHAPE)] * len(protein_ids)) + "\n")
    f.write("FIELD_LABELS\t" + "\t".join(protein_ids) + "\n")
    if FIELD_COLORS and len(FIELD_COLORS) == len(protein_ids):
        f.write("FIELD_COLORS\t" + "\t".join(FIELD_COLORS) + "\n")
    f.write("\nDATA\n")
    for sp, vals in rows:
        f.write(sp + "\t" + "\t".join(map(str, vals)) + "\n")

print(f"Wrote iTOL dataset: {itol_path}")
print(f"Wrote target-OG binary matrix TSV: {out_tsv_path}")

print("\nProtein -> UNIQUE Orthogroup mapping (anchored to vibrio.cholerae column):")
for p in protein_ids:
    print(f"{p}\t{prot_to_unique_og[p]}")
