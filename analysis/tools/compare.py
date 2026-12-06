"""Compare two calibrations (database.json files): what a change would do.

    python analysis/tools/compare.py old.json new.json > changes.md

Lists buffers added or removed, and every pKa parameter whose value moved,
in its own units and in units of the larger of the two uncertainties.
"""
import json
import sys

TERMS = [("pKa", "pKa0"), ("dH_kJ_mol", "dH (kJ/mol)"), ("dCp_kJ_mol_K", "dCp (kJ/mol/K)"), ("b_per_M", "b (1/M)")]
SHOWN = 1.0   # list changes larger than this many uncertainties


def sites(db):
    out = {}
    for b in db.get("buffers", []):
        for p in b["pKa_parameters"]:
            if "anchor" not in p:
                out[(b["buffer_id"], p["pKa_index"])] = p
    return out


def main(old_path, new_path):
    old, new = (json.load(open(p)) for p in (old_path, new_path))
    lines = ["### Changes to the calibration", ""]
    if not old.get("buffers"):
        print("\n".join(lines + ["No previous calibration to compare with.", ""]))
        return
    if "T0_K" not in old:
        print("\n".join(lines + ["The live calibration was made by the previous (Julia) pipeline, so it is not compared.", ""]))
        return
    old_ids = {b["buffer_id"] for b in old["buffers"]}
    new_ids = {b["buffer_id"] for b in new["buffers"]}
    for label, ids in (("Added", new_ids - old_ids), ("Removed", old_ids - new_ids)):
        if ids:
            lines.append(f"{label}: {', '.join(sorted(ids))}")
    rows = []
    a, b = sites(old), sites(new)
    for key in sorted(a.keys() & b.keys()):
        for term, name in TERMS:
            if term not in a[key] or term not in b[key]:
                continue
            (v0, e0), (v1, e1) = a[key][term], b[key][term]
            err = max(e0, e1, 1e-12)
            if abs(v1 - v0) > SHOWN * err:
                rows.append(f"| {key[0]} | {key[1]} | {name} | {v0:.4g} ± {e0:.2g} | {v1:.4g} ± {e1:.2g} | {(v1 - v0) / err:+.1f} |")
    if rows:
        lines += ["", f"Parameters that moved by more than {SHOWN:g} uncertainty:", "",
                  "| buffer | site | term | before | after | change / uncertainty |", "|---|---|---|---|---|---|"] + rows
    elif not (new_ids ^ old_ids):
        lines.append(f"No parameter moved by more than {SHOWN:g} uncertainty.")
    print("\n".join(lines + [""]))


if __name__ == "__main__":
    main(*sys.argv[1:3])
