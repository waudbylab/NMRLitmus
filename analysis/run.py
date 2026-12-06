"""Build the calibration from everything in data/.

    python analysis/run.py [output folder]

For each solvent:
  1. fit every block on its own (quality control, and starting values);
  2. fit all blocks of that solvent together: the calibration;
  3. write a summary, plots and the calibration file.
"""
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from litmus import settings
from litmus.data import read_anchor, read_buffers, read_datasets
from litmus.fit import fit
from litmus.report import calibration_file, plot_buffer, plot_ph, summary

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def main(out):
    out = Path(out)
    buffers = read_buffers(DATA / "buffers", settings.ROUGH_PKA_ERR)
    datasets = read_datasets(DATA / "datasets", buffers)

    by_solvent = defaultdict(list)
    for d in datasets:
        by_solvent[d.solvent].append(d)

    for solvent, sets in by_solvent.items():
        anchor = read_anchor(DATA / "anchors" / f"{solvent}.toml")
        blocks = [b for d in sets for b in d.blocks]
        warnings = []
        for b in blocks:
            value, extrapolated = anchor.pka(b.temperature, b.ionic_strength)
            if extrapolated and any(l.split("_")[1] == anchor.buffer for l in b.shifts):
                warnings.append(f"{b.name}: anchor pKa {value:.3f} is extrapolated beyond the anchor table")

        print(f"[{solvent}] fitting {len(blocks)} blocks one at a time")
        block_fits = [fit([b], buffers, anchor) for b in blocks]

        # starting values for the calibration: block-fit pH, averaged block-fit parameters
        start_pH = {(b.name, b.samples[s]): f.pH(0, s)[0]
                    for b, f in zip(blocks, block_fits) for s in range(len(b.samples)) if f.pH(0, s)}
        collected = defaultdict(list)
        for f in block_fits:
            for name, value in zip(f.parameters.names, f.x):
                if name[0] != "pH":
                    collected[name].append(value)
        start = {name: float(np.mean(v)) for name, v in collected.items()}

        print(f"[{solvent}] fitting all blocks together")
        cal = fit(blocks, buffers, anchor, start_pH=start_pH, start=start)

        for i, s in cal.undetermined_samples():
            warnings.append(f"{blocks[i].name}: sample {blocks[i].samples[s]} has no informative indicator; its pH is undetermined")
        for k, site, err in cal.restraint_dominated():
            warnings.append(f"{k} pKa {site}: restraint-dominated (uncertainty {err:.2f})")

        folder = out / solvent
        (folder / "plots").mkdir(parents=True, exist_ok=True)
        (folder / "summary.md").write_text(summary(solvent, cal, block_fits, warnings))
        calibration_file(folder / f"calibration-{solvent}.json", solvent, cal, sets)
        for key in sorted({o.label.split("_")[1] for o in cal.observations}, key=str.lower):
            plot_buffer(folder / "plots" / f"{key}.png", key, cal, block_fits)
        for d in sets:
            plot_ph(folder / "plots" / f"pH-{d.name}.png", d, cal, block_fits)
        print(f"[{solvent}] written to {folder}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "build")
