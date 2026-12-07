"""One-off conversion of the 2025 datasets (Mitala & Waudby) from the old YAML
format on main (data/valarie_d2o/, data/valarie_group1_h2o/) into the current
dataset format: dataset.toml plus one peaktrack-style folder per nucleus per
block.

    python analysis/tools/convert_2025_yaml.py <old folder> <new dataset name>

Decisions, stated here so they can be checked:

* Column labels are renamed to the labels in data/buffers/ (RENAME below).
  Multi-resonance buffers were matched by comparing with the 2026 D2O
  calibration: e.g. imidazole Hb (7.76 -> 8.69 ppm) is H_imid_1.
* Shifts are taken as already referenced (1H to DSS, other nuclei via Xi).
  At 298 K they agree with the 2026 D2O calibration to about 0.002 ppm (1H)
  and 0.03 ppm (19F).
* The old "I" column is the added NaCl. The ionic strength of each series is
  taken as NaCl + BUFFER_IONIC_STRENGTH (the buffer mixture itself).
* Each ionic strength is its own set of tubes, measured at every temperature,
  so samples are numbered 1-30 at the first ionic strength, 31-60 at the
  second, and so on; a sample keeps its number at every temperature.
* The "pH" column (meter readings, pH* in D2O) becomes the electrode pH of
  each block and the nominal pH used to start the fit.
* "missing" values become NA.
"""
import sys
from collections import OrderedDict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
BUFFER_IONIC_STRENGTH = 0.03   # M, from the buffer mixture before NaCl is added

# (old file stem, old column) -> label in data/buffers/
RENAME = {
    ("acetate", "1H(Hmet,s)"): "H_acetate_1",
    ("cacodylate", "1H(Hmet,s)"): "H_caco_1",
    ("dfhba", "19F(F)"): "F_DFHBA_1",
    ("formate", "1H(H,s)"): "H_formate_1",
    ("imidazole", "1H(Ha,s)"): "H_imid_2",
    ("imidazole", "1H(Hb,s)"): "H_imid_1",
    ("maleate", "1H(H,s)"): "H_maleate_1",
    ("phosphate", "31P(P,s)"): "P_phosphate_1",
    ("piperazine", "1H(H_piperazine,s)"): "H_piperazine_1",
    ("tfp", "19F(F_ortho)"): "F_TFP_1",
    ("tfp", "19F(F_para)"): "F_TFP_2",
    ("tfp", "1H(H_meta)"): "H_TFP_1",
    ("tris", "1H(H,s)"): "H_tris_1",
    ("HEPES", "1H(Ha)"): "H_HEPES_1",
    ("HEPES", "1H(Hb)"): "H_HEPES_2",
    ("HEPES", "1H(Hc)"): "H_HEPES_3",
    ("HEPES", "1H(Hd)"): "H_HEPES_4",
}
SOLVENT = {"100% D2O": "D2O", "10% D2O": "H2O"}


def read_old(folder):
    """{(NaCl, T): {"pH": [...], "shifts": {nucleus: {label: [...]}}}} and the sample metadata."""
    meta = yaml.safe_load((folder / "sample.yaml").read_text())
    blocks = OrderedDict()
    for path in sorted(folder.glob("*.yaml")):
        if path.stem == "sample":
            continue
        lines = [l.split() for l in yaml.safe_load(path.read_text())["data"].strip().splitlines()]
        header = lines[0]
        columns = header[3:]
        for row in lines[1:]:
            nacl, T, pH = float(row[0]), float(row[1]), float(row[2])
            block = blocks.setdefault((nacl, T), {"pH": [], "shifts": {}, "count": {}})
            # the rows of each file give the spectra of a block in order; the
            # first file read sets the pH list, the others must match it
            n = block["count"].get(path.stem, 0)
            block["count"][path.stem] = n + 1
            if n == len(block["pH"]):
                block["pH"].append(pH)
            elif block["pH"][n] != pH:
                raise ValueError(f"{path.name}: sample {n + 1} at {T} K, {nacl} M has pH {pH}, expected {block['pH'][n]}")
            for col, value in zip(columns, row[3:]):
                label = RENAME[(path.stem, col)]
                nucleus = col.split("(")[0]
                series = block["shifts"].setdefault(nucleus, {}).setdefault(label, [])
                series.append(None if value == "missing" else float(value))
    for block in blocks.values():
        del block["count"]
    return meta, blocks


def write_peaktrack(folder, nucleus, nominal, columns, source):
    folder.mkdir(parents=True, exist_ok=True)
    reference = ("# Referenced to DSS, placed at 0.0 ppm" if nucleus == "1H" else
                 "# Referenced indirectly to DSS on the IUPAC unified scale (Xi)")
    lines = [f"# Converted from {source} by analysis/tools/convert_2025_yaml.py",
             f"# Number of spectra: {len(nominal)}", f"# Nucleus: {nucleus}", "# Coordinates: Nominal pH", reference]
    labels = sorted(columns)
    lines.append(",".join(["plane", "Nominal pH"] + [f"{l} (ppm)" for l in labels]))
    for s in range(len(nominal)):
        values = ["NA" if columns[l][s] is None else f"{columns[l][s]:.6f}" for l in labels]
        lines.append(",".join([str(s + 1), f"{nominal[s]:g}"] + values))
    (folder / "referencedshifts.csv").write_text("\n".join(lines) + "\n")


def toml_string(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


def main(old, name):
    old = Path(old)
    out = ROOT / "data" / "datasets" / name
    meta, blocks = read_old(old)
    source = f"data/{old.name}/ on main"

    # each ionic strength is its own set of tubes: number them on from the last
    first_sample, next_sample = {}, 1
    for (nacl, _), block in blocks.items():
        if nacl not in first_sample:
            first_sample[nacl] = next_sample
            next_sample += len(block["pH"])

    toml = [f"# Converted from {source} by analysis/tools/convert_2025_yaml.py",
            "# (see that script for the decisions made in the conversion).", "",
            f"title = {toml_string(meta['title'].replace('–', '-'))}",
            f'solvent = "{SOLVENT[meta["solvent"]]}"',
            'referencing = "1H to DSS; 19F and 31P indirectly via Xi (as in the original analysis)"',
            f"date_measured = {toml_string(meta['date_measured'])}",
            f"temperature_calibration = {toml_string(meta['temperature_calibration'])}",
            f"pH_calibration = {toml_string(' '.join(meta['pH_calibration'].split()))}",
            f"ionic_strength_control = {toml_string(meta['ionic_strength_control'])}", ""]
    for a in meta["authors"]:
        toml.append("[[authors]]")
        toml += [f"{k} = {toml_string(v)}" for k, v in a.items()]
        toml.append("")

    for (nacl, T), block in blocks.items():
        I = round(nacl + BUFFER_IONIC_STRENGTH, 3)
        folders = []
        for nucleus, columns in block["shifts"].items():
            folder = f"{nucleus}-{T:g}K-{1000 * nacl:g}mM"
            write_peaktrack(out / folder, nucleus, block["pH"], columns, source)
            folders.append(folder)
        start = first_sample[nacl]
        n = len(block["pH"])
        toml += ["[[block]]", f"temperature_K = {T:g}",
                 f"ionic_strength_M = {I:g}              # {1000 * nacl:g} mM NaCl + buffers",
                 "shifts = [" + ", ".join(f'"{f}"' for f in sorted(folders)) + "]",
                 f"samples = [{', '.join(str(start + k) for k in range(n))}]",
                 f"electrode_pH = [{', '.join(f'{p:g}' for p in block['pH'])}]", ""]
    out.mkdir(parents=True, exist_ok=True)
    (out / "dataset.toml").write_text("\n".join(toml))
    print(f"wrote {out}: {len(blocks)} blocks")


if __name__ == "__main__":
    main(*sys.argv[1:3])
