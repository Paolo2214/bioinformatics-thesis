from pathlib import Path
import pandas as pd
import re

ORTHOGROUPS_TSV = "gamma_proteomes/OrthoFinder/Results_Feb06/Orthogroups/Orthogroups.tsv"
VCHOL_COL = "vibrio.cholerae"  

protein_ids = [
    "WP_071178618.1",
    "WP_071178619.1",
    "WP_071178620.1",
    "WP_071178623.1",
    "WP_000378642.1",
]

OUT_TSV = "vchol_target_proteins_orthogroup_hits.tsv"

def normalize_id(x: str) -> str:
    return str(x).strip()

token_splitter = re.compile(r"\s*,\s*")

og = pd.read_csv(ORTHOGROUPS_TSV, sep="\t")
og.columns = [normalize_id(c) for c in og.columns]

if "Orthogroup" not in og.columns:
    raise ValueError("Expected a column named 'Orthogroup' in Orthogroups.tsv")

if VCHOL_COL not in og.columns:
    candidates = [c for c in og.columns if "chol" in c.lower() or "vibrio" in c.lower()]
    raise ValueError(
        f"Could not find column '{VCHOL_COL}'.\n"
        f"Candidates: {candidates[:30]}\n"
        f"First columns: {og.columns[:10].tolist()}"
    )

targets = [normalize_id(p) for p in protein_ids]
target_set = set(targets)

hits = {p: set() for p in targets}

for _, row in og.iterrows():
    og_id = normalize_id(row["Orthogroup"])
    cell = row[VCHOL_COL]

    if pd.isna(cell):
        continue

    cell = normalize_id(cell)
    if cell == "":
        continue

    members = {normalize_id(pid) for pid in token_splitter.split(cell) if normalize_id(pid)}
    common = members.intersection(target_set)

    for p in common:
        hits[p].add(og_id)

report_rows = []
for p in targets:
    ogs = sorted(hits[p])
    status = (
        "NOT_FOUND" if len(ogs) == 0 else
        "UNIQUE" if len(ogs) == 1 else
        "MULTIPLE"
    )
    report_rows.append({
        "protein_id": p,
        "status": status,
        "n_orthogroups_in_vibrio_cholerae": len(ogs),
        "orthogroups": ",".join(ogs)
    })

report = pd.DataFrame(report_rows)
print(f"\nChecked {len(targets)} target protein IDs against column '{VCHOL_COL}'.\n")
for _, r in report.iterrows():
    p = r["protein_id"]
    status = r["status"]
    n = r["n_orthogroups_in_vibrio_cholerae"]
    ogs = r["orthogroups"] if r["orthogroups"] else "-"
    print(f"{p}\t{status}\t(n={n})\t{ogs}")

out_path = Path(OUT_TSV)
out_path.parent.mkdir(parents=True, exist_ok=True)
report.to_csv(out_path, sep="\t", index=False)
print(f"\nWrote report: {out_path.resolve()}\n")
