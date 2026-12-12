"""Make a synthetic H2O dataset for testing: SYNTHETIC DATA, NOT MEASUREMENTS.

    python analysis/tools/synthetic.py

Writes data/datasets/synthetic-h2o/ (peaktrack-style shift tables for 4
temperatures x 3 ionic strengths, plus dataset.toml and truth.toml with the
parameters used) and data/anchors/H2O.toml (a synthetic anchor table). Both
must be deleted before real H2O data are added.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from litmus import settings
from litmus.model import apparent_pka, davies, debye_huckel_A, limiting_shift, observed_shift

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "datasets" / "synthetic-h2o"
TEMPERATURES = [283.0, 298.0, 310.0, 323.0]
IONIC_STRENGTHS = [0.03, 0.18, 0.33]
NOISE = {"1H": 0.0005, "19F": 0.003, "31P": 0.002}
rng = np.random.default_rng(1)

# "True" parameters: buffer -> (charge, [(pKa0, dH, dCp, b) per site]); the anchor
# site (phosphate 2) comes from the anchor table instead.
SITES = {
    "formate":    (0, [(3.75, -0.2, 0.0, 0.15)]),
    "acetate":    (0, [(4.76, -0.4, -0.14, 0.20)]),
    "succinate":  (0, [(4.21, 3.0, 0.0, 0.20), (5.64, -0.5, 0.0, 0.30)]),
    "imidazole":  (1, [(6.99, 36.6, 0.0, 0.30)]),
    "Tris":       (1, [(8.07, 47.5, -0.06, 0.25)]),
    "TFP":        (0, [(7.30, 25.0, 0.0, 0.20)]),
    "piperazine": (2, [(5.33, 31.1, 0.0, 0.35), (9.73, 42.9, 0.0, 0.20)]),
    "glycine":    (1, [(2.35, 4.0, 0.0, 0.05), (9.78, 44.2, 0.0, 0.20)]),
    "DFHBA":      (0, [(3.07, 0.0, 0.0, 0.10), (8.58, 20.0, 0.0, 0.40)]),
    "phosphate":  (0, [(2.15, -8.0, 0.0, 0.0), None, (12.35, 16.0, 0.0, 0.0)]),
}
# resonance -> limiting shifts (ppm) per state; temperature and ionic-strength
# coefficients are drawn at random below
SHIFTS = {
    "H_formate": ("1H", [8.2236, 8.4419]),
    "H_acetate": ("1H", [2.0830, 1.9017]),
    "H_succinate_1": ("1H", [2.6726, 2.5305, 2.3882]),
    "H_imidazole_1": ("1H", [8.6855, 7.7596]),
    "H_imidazole_2": ("1H", [7.4725, 7.1212]),
    "H_Tris": ("1H", [3.7253, 3.5026]),
    "H_TFP": ("1H", [6.8607, 6.6856]),
    "F_TFP_ortho": ("19F", [-131.5236, -133.7413]),
    "H_piperazine": ("1H", [3.5842, 3.1109, 2.9014]),
    "H_glycine": ("1H", [3.8578, 3.5438, 3.2967]),
    "H_DFHBA": ("1H", [6.5769, 6.4990, 6.0857]),
    "F_DFHBA": ("19F", [-109.5603, -114.2868, -116.2375]),
    "P_phosphate": ("31P", [0.0622, 0.0964, 2.6992, 2.7195]),
}
COEFFS = {label: [(rng.normal(0, 3e-4 if nuc == "1H" else 4e-3), rng.normal(0, 0.01 if nuc == "1H" else 0.1))
                  for _ in d] for label, (nuc, d) in SHIFTS.items()}


def anchor_pka(T, I):
    """Synthetic anchor: phosphate pKa 2 with literature-like temperature and
    ionic-strength dependence (Davies, protonated charge -1)."""
    return float(apparent_pka(7.198, 3.6, -0.23, 0.0, -1, T, I, settings.T0))


def write_peaktrack(folder, nucleus, nominal, columns):
    folder.mkdir(parents=True, exist_ok=True)
    reference = ("# Referenced to DSS, placed at 0.0 ppm" if nucleus == "1H" else
                 "# Referenced indirectly to DSS in a 1H analysis of the same samples, on the IUPAC unified scale (Xi = 1)")
    lines = ["# SYNTHETIC DATA (analysis/tools/synthetic.py)", "# Analysis: peak tracking (1D)",
             f"# Number of spectra: {len(nominal)}", f"# Nucleus: {nucleus}", "# Coordinates: Nominal pH", reference]
    names = ["plane", "Nominal pH"] + (["DSS (ppm)"] if nucleus == "1H" else []) + [f"{l} (ppm)" for l in columns]
    lines.append(",".join(names))
    for s in range(len(nominal)):
        row = [str(s + 1), f"{nominal[s]:g}"] + (["0"] if nucleus == "1H" else [])
        row += ["NA" if np.isnan(columns[l][s]) else f"{columns[l][s]:.6f}" for l in columns]
        lines.append(",".join(row))
    (folder / "referencedshifts.csv").write_text("\n".join(lines) + "\n")


def main():
    nominal = np.round(np.linspace(11.0, 2.0, 24), 2)
    blocks = []
    for I in IONIC_STRENGTHS:
        # each ionic strength is its own titration; the electrode is off by a
        # smooth error plus noise, as seen in the real data
        true298 = nominal - 0.03 * (nominal - 7) + rng.normal(0, 0.08, len(nominal))
        for T in TEMPERATURES:
            # alkaline (amine-buffered) samples lose pH on warming
            pH = true298 - 0.015 * (T - 298) / (1 + np.exp(-(true298 - 8)))
            by_nucleus = {}
            for label, (nuc, deltas) in SHIFTS.items():
                key = label.split("_")[1]
                z, sites = SITES[key]
                pkas = [anchor_pka(T, I) if site is None else
                        float(apparent_pka(*site[:3], site[3], z - k, T, I, settings.T0))
                        for k, site in enumerate(sites)]
                d = [float(limiting_shift(d0, aT, aI, T, I, settings.T0)) for d0, (aT, aI) in zip(deltas, COEFFS[label])]
                values = observed_shift(pH, np.tile(pkas, (len(pH), 1)), np.tile(d, (len(pH), 1)))
                values = values + rng.normal(0, NOISE[nuc], len(pH))
                by_nucleus.setdefault(nuc, {})[label] = values
            folders = []
            for nuc, columns in by_nucleus.items():
                name = f"{nuc}-{T:g}K-{1000 * I:g}mM"
                write_peaktrack(OUT / name, nuc, nominal, columns)
                folders.append(name)
            blocks.append((T, I, folders))

    toml = ['# SYNTHETIC DATA made by analysis/tools/synthetic.py. Delete before adding real H2O data.',
            'title = "Synthetic H2O dataset for testing"', 'solvent = "H2O"',
            'referencing = "Internal DSS for 1H; 19F and 31P referenced indirectly via Xi"',
            'date_measured = "synthetic"', 'temperature_calibration = "synthetic"', 'pH_calibration = "synthetic"',
            'ionic_strength_control = "synthetic"', '', '[[authors]]', 'name = "synthetic"', '']
    for T, I, folders in blocks:
        toml += ["[[block]]", f"temperature_K = {T:g}", f"ionic_strength_M = {I:g}",
                 "shifts = [" + ", ".join(f'"{f}"' for f in folders) + "]", ""]
    (OUT / "dataset.toml").write_text("\n".join(toml))

    truth = ["# True parameters used to make the synthetic data", f"T0 = {settings.T0}", ""]
    for key, (z, sites) in SITES.items():
        for k, site in enumerate(sites, start=1):
            if site is not None:
                truth.append(f'"{key} {k}" = {{ pKa0 = {site[0]}, dH = {site[1]}, dCp = {site[2]}, b = {site[3]} }}')
    (OUT / "truth.toml").write_text("\n".join(truth) + "\n")

    rows = [f"  [{T:g}, {I:g}, {anchor_pka(T, I):.4f}]," for I in IONIC_STRENGTHS for T in TEMPERATURES]
    (ROOT / "data" / "anchors" / "H2O.toml").write_text("\n".join([
        "# SYNTHETIC anchor table made by analysis/tools/synthetic.py. Replace with real values.",
        "# Phosphate pKa 2: pKa0 7.198, dH 3.6 kJ/mol, dCp -0.23 kJ/mol/K, Davies with z = -1.",
        'buffer = "phosphate"', "site = 2", 'source = "SYNTHETIC"', "", "rows = [",
        "  # T (K), I (M), pKa"] + rows + ["]", ""]))
    print(f"wrote {OUT} and data/anchors/H2O.toml")


if __name__ == "__main__":
    main()
