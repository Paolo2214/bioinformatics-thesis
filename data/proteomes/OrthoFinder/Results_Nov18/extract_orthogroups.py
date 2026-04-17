from pathlib import Path
import pandas as pd
import re

ORTHOGROUPS_TSV = "Orthogroups/Orthogroups.tsv"   # adjust path
protein_ids = [
    "WP_071178618.1",
    "WP_071178619.1",
    "WP_071178620.1",
    "WP_071178623.1",
    "WP_000378642.1",
]

ITOL_OUT_TXT = "itol_binary_presence_absence.txt"

DATASET_LABEL = "Query protein orthogroup presence/absence"
DATASET_COLOR = "#ff0000"  # used if FIELD_COLORS not set
FIELD_SHAPE = 2           # 1=rect,2=circle,3=star,4=triR,5=triL,6=check
FIELD_COLORS = ["#e41a1c", "#377eb8", "#4daf4a", "#984ea3", "#ff7f00"]  # one per protein

def normalize_id(x: str) -> str:
    return str(x).strip()

og = pd.read_csv(ORTHOGROUPS_TSV, sep="\t")
og.columns = [normalize_id(c) for c in og.columns]

species_cols = [c for c in og.columns if c != "Orthogroup"]

lookup = {}
token_splitter = re.compile(r"\s*,\s*")

for _, row in og.iterrows():
    og_id = row["Orthogroup"]
    for sp in species_cols:
        cell = row[sp]
        if pd.isna(cell) or normalize_id(cell) == "":
            continue
        for pid in token_splitter.split(normalize_id(cell)):
            pid = normalize_id(pid)
            if pid and pid not in lookup:
                lookup[pid] = og_id

prot_to_og = {p: lookup.get(normalize_id(p)) for p in protein_ids}

target_ogs = sorted({ogid for ogid in prot_to_og.values() if ogid is not None})
sub = og.loc[og["Orthogroup"].isin(target_ogs), ["Orthogroup"] + species_cols].copy()

og_presence = {}
for _, row in sub.iterrows():
    ogid = row["Orthogroup"]
    pres = {}
    for sp in species_cols:
        val = row[sp]
        pres[sp] = 0 if pd.isna(val) or normalize_id(val) == "" else 1
    og_presence[ogid] = pres

rows = []
for sp in species_cols:
    values = []
    for p in protein_ids:
        ogid = prot_to_og.get(p)
        if ogid is None:
            values.append(0)  # or -1 if you prefer "omit"
        else:
            values.append(og_presence[ogid][sp])
    rows.append((sp, values))

with open(ITOL_OUT_TXT, "w") as f:
    f.write("DATASET_BINARY\n")
    f.write("SEPARATOR\tTAB\n\n")

    f.write(f"DATASET_LABEL\t{DATASET_LABEL}\n")
    f.write(f"COLOR\t{DATASET_COLOR}\n\n")

    # shapes
    f.write("FIELD_SHAPES\t" + "\t".join([str(FIELD_SHAPE)] * len(protein_ids)) + "\n")
    # labels (use protein IDs; change to gene names if you want)
    f.write("FIELD_LABELS\t" + "\t".join(protein_ids) + "\n")
    # optional per-field colors
    if FIELD_COLORS and len(FIELD_COLORS) == len(protein_ids):
        f.write("FIELD_COLORS\t" + "\t".join(FIELD_COLORS) + "\n")

    f.write("\nDATA\n")
    for sp, vals in rows:
        f.write(sp + "\t" + "\t".join(map(str, vals)) + "\n")

print(f"Wrote iTOL dataset: {ITOL_OUT_TXT}")

