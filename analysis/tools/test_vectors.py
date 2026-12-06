"""Write test vectors from the Python model for the web app's JavaScript copy.

    python analysis/tools/test_vectors.py

writes src/numerical/modelVectors.json, which src/numerical/bufferModel.test.js
checks against bufferModel.js. Re-run whenever model.py changes.
"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "analysis"))
from litmus import settings                                    # noqa: E402
from litmus.data import read_anchor                            # noqa: E402
from litmus.model import apparent_pka, observed_shift          # noqa: E402

rng = np.random.default_rng(1)
T0 = settings.T0

pka = []
for _ in range(40):
    p = {"pKa": float(rng.uniform(2, 11)), "dH_kJ_mol": float(rng.uniform(-10, 50)),
         "dCp_kJ_mol_K": float(rng.uniform(-0.3, 0.1)), "b_per_M": float(rng.uniform(-0.3, 0.5)),
         "protonated_charge": int(rng.integers(-2, 3))}
    T, I = float(rng.uniform(275, 330)), float(rng.uniform(0, 0.5))
    expected = apparent_pka(p["pKa"], p["dH_kJ_mol"], p["dCp_kJ_mol_K"], p["b_per_M"], p["protonated_charge"], T, I, T0)
    pka.append({"params": p, "T": T, "I": I, "expected": float(expected)})

anchor_file = ROOT / "data" / "anchors" / "D2O.toml"
a = read_anchor(anchor_file)
table = {"temperature_K": a.temperatures.tolist(), "ionic_strength_M": a.ionic_strengths.tolist(),
         "pKa": a.pka_table.tolist()}
anchor = []
for T, I in [(298, 0.03), (290, 0.1), (283, 0.33), (323, 0.18), (275, 0.01), (330, 0.5), (305.5, 0.25)]:
    value, extrapolated = a.pka(T, I)
    anchor.append({"T": T, "I": I, "expected": float(value), "extrapolated": bool(extrapolated)})

shifts = []
for _ in range(20):
    pkas = sorted(rng.uniform(2, 11, int(rng.integers(1, 4))).tolist())
    deltas = rng.uniform(0, 10, len(pkas) + 1).tolist()
    pH = float(rng.uniform(1, 13))
    shifts.append({"pKas": pkas, "deltas": deltas, "pH": pH,
                   "expected": float(observed_shift(np.array([pH]), np.array([pkas]), np.array([deltas]))[0])})

out = {"T0": T0, "pKa": pka, "anchor": {"table": table, "cases": anchor}, "shifts": shifts}
(ROOT / "src" / "numerical" / "modelVectors.json").write_text(json.dumps(out, indent=1))
print("written src/numerical/modelVectors.json")
