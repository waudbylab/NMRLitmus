"""Build the calibration from everything in data/.

    python analysis/run.py [output folder]

For each solvent:
  1. fit every block on its own (quality control, and starting values);
  2. fit all blocks of that solvent together: the calibration;
  3. write a summary, plots and the calibration file.
"""
import json
import os
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import repeat
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from litmus import settings
from litmus.data import read_anchor, read_buffers, read_datasets
from litmus.fit import fit
from litmus.qc import diagnose
from litmus.report import (CONSISTENCY_PLOT, database_entries, database_file, discrepancy_plot_name, plot_buffer,
                           plot_consistency, plot_discrepancy, plot_ph, plot_pka, plot_removal, points_file,
                           removal_plot_name, report_index, report_page, summary)

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def check_block(block, buffers, anchor):
    """Fit one block on its own and check it (run in parallel over blocks)."""
    f = fit([block], buffers, anchor)
    return f, diagnose(block, f, buffers, anchor)


def main(out):
    out = Path(out)
    buffers = read_buffers(DATA / "buffers", settings.ROUGH_PKA_ERR)
    datasets = read_datasets(DATA / "datasets", buffers)

    by_solvent = defaultdict(list)
    for d in datasets:
        by_solvent[d.solvent].append(d)

    entries = []
    for solvent, sets in by_solvent.items():
        anchor = read_anchor(DATA / "anchors" / f"{solvent}.toml")
        blocks = [b for d in sets for b in d.blocks]
        warnings = []
        for b in blocks:
            value, extrapolated = anchor.pka(b.temperature, b.ionic_strength)
            if extrapolated and any(l.split("_")[1] == anchor.buffer for l in b.shifts):
                warnings.append(f"{b.name}: anchor pKa {value:.3f} is extrapolated beyond the anchor table")

        print(f"[{solvent}] fitting and checking {len(blocks)} blocks one at a time")
        with ProcessPoolExecutor() as pool:
            checked = list(pool.map(check_block, blocks, repeat(buffers), repeat(anchor)))
        block_fits = [f for f, _ in checked]
        diagnoses = [d for _, d in checked]

        # starting values for the calibration: block-fit pH, averaged block-fit parameters
        start_pH = {(b.name, b.samples[s]): f.pH(0, s)[0]
                    for b, f in zip(blocks, block_fits) for s in range(len(b.samples)) if f.pH(0, s)}
        collected = defaultdict(list)
        for f in block_fits:
            for name, value in zip(f.parameters.names, f.x):
                if name[0] != "pH":
                    collected[name].append(value)
        start = {name: float(np.mean(v)) for name, v in collected.items()}

        if len(blocks) == 1:
            cal = block_fits[0]      # with one block the joint fit is the block fit
        else:
            print(f"[{solvent}] fitting all blocks together")
            cal = fit(blocks, buffers, anchor, start_pH=start_pH, start=start)

        for i, s in cal.undetermined_samples():
            warnings.append(f"{blocks[i].name}: sample {blocks[i].samples[s]} has no informative indicator; its pH is undetermined")
        for k, site in ((n[1], n[2]) for n in cal.parameters.names if n[0] == "pKa0"):
            value, rough, err = cal.term(("pKa0", k, site))[0], buffers[k].rough_pka[site - 1], buffers[k].rough_pka_err[site - 1]
            if abs(value - rough) > 3 * err:
                warnings.append(f"{k} pKa {site}: fitted {value:.2f}, far from its rough value {rough} ± {err}; "
                                "usually a sign that something else in the data is wrong.")
        for k, site, err in cal.restraint_dominated():
            value = cal.term(("pKa0", k, site))[0]
            rough, width = buffers[k].rough_pka[site - 1], buffers[k].rough_pka_err[site - 1]
            warnings.append(f"{k} pKa {site}: poorly determined by the data ({value:.2f} ± {err:.2f}, "
                            f"against the rough value {rough} ± {width} in the buffer file).")

        folder = out / solvent
        (folder / "plots").mkdir(parents=True, exist_ok=True)
        plots = []
        for d in sets:
            plots.append(folder / "plots" / f"pH-{d.name}.png")
            plot_ph(plots[-1], d, cal)
        for f, d in zip(block_fits, diagnoses):
            plot_discrepancy(folder / discrepancy_plot_name(d.block), f, 0)
            plot_removal(folder / removal_plot_name(d.block), d)
        if len(blocks) > 1:
            plot_consistency(folder / "plots" / CONSISTENCY_PLOT, cal, block_fits)
        for key in sorted({o.label.split("_")[1] for o in cal.observations}, key=str.lower):
            plots.append(folder / "plots" / f"{key}.png")
            plot_buffer(plots[-1], key, cal, block_fits)
            if len(blocks) > 1:
                plots.append(folder / "plots" / f"pKa-{key}.png")
                plot_pka(plots[-1], key, cal, block_fits)
        text = summary(solvent, cal, block_fits, diagnoses, warnings, plots)
        (folder / "summary.md").write_text(text)
        report_page(folder / "index.html", text, f"Calibration: {solvent}")
        points_file(folder / "points.csv", cal)
        entries.append(database_entries(solvent, cal, sets))
        print(f"[{solvent}] written to {folder}")

    version = json.loads((ROOT / "package.json").read_text())["version"]
    database_file(out / "database.json", entries, version)
    build_info = os.environ.get("BUILD_INFO", "Local build.")
    report_index(out / "index.html", list(by_solvent), build_info)
    print(f"database written to {out / 'database.json'}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ROOT / "build")
