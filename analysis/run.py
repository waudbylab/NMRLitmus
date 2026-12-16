"""Build the calibration from everything in data/.

    python analysis/run.py [output folder]

For each solvent:
  1. fit every block on its own (starting values, and for comparison in plots);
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
from litmus.report import (buffer_keys, database_entries, database_file, plot_buffer, plot_ph, plot_pka,
                           plot_shifts, points_file, report_index, report_page, summary)

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def fit_block(block, buffers, anchor):
    """Fit one block on its own (run in parallel over blocks)."""
    return fit([block], buffers, anchor)


def main(out):
    out = Path(out)
    buffers = read_buffers(DATA / "buffers", settings.SITE_PRIOR_WIDTH)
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

        print(f"[{solvent}] fitting {len(blocks)} blocks one at a time")
        with ProcessPoolExecutor() as pool:
            block_fits = list(pool.map(fit_block, blocks, repeat(buffers), repeat(anchor)))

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
            warnings.append(f"{blocks[i].name}: sample {blocks[i].samples[s]} has no informative indicator; its pH comes mainly from the electrode reading")
        units = {"pKa0": "", "dH": " kJ/mol", "dCp": " kJ/mol/K", "b": " 1/M"}
        for name, (centre, width) in cal.priors.items():
            term, k, site = name
            if term in units and abs(cal.term(name)[0] - centre) > 3 * width:
                warnings.append(f"{k} pKa {site}: {term} fitted {cal.term(name)[0]:.3g}{units[term]}, "
                                f"far from its prior {centre:g} ± {width:g}; usually a sign that something "
                                "else in the data is wrong.")
        for k in sorted({name[1] for name in cal.priors if name[0] in units}):
            for site in range(1, buffers[k].nsites + 1):
                note = cal.site_note(k, site)
                if note:
                    warnings.append(f"{k} pKa {site}: {note} (the data barely determine these terms).")

        folder = out / solvent
        (folder / "plots").mkdir(parents=True, exist_ok=True)
        ph_plots, plots_by_buffer = [], {}
        for d in sets:
            ph_plots.append(folder / "plots" / f"pH-{d.name}.png")
            plot_ph(ph_plots[-1], d, cal)
        for key in buffer_keys(cal):
            mine = plots_by_buffer.setdefault(key, [folder / "plots" / f"{key}.png"])
            plot_buffer(mine[0], key, cal)
            if len(blocks) > 1:
                mine += [folder / "plots" / f"pKa-{key}.png", folder / "plots" / f"shifts-{key}.png"]
                plot_pka(mine[1], key, cal, block_fits)
                plot_shifts(mine[2], key, cal, block_fits)
        text = summary(solvent, cal, warnings, plots_by_buffer, ph_plots, block_fits)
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
