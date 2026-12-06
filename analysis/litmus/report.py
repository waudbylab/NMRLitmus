"""Outputs: summary, plots and the calibration file."""
import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from . import settings

COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]


def _style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)


def _fmt(value_err):
    if value_err is None:
        return ""
    v, e = value_err
    return f"{v:.4g} ± {e:.2g}"


# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------

def summary(solvent, calibration, block_fits, warnings):
    """Markdown summary of one solvent's calibration and its block fits."""
    cal = calibration
    lines = [f"# Calibration: {solvent}", ""]
    lines += [f"Anchor: {cal.anchor.buffer} pKa {cal.anchor.site}, source: {cal.anchor.source or 'not given'}", ""]
    if warnings:
        lines += ["## Warnings", ""] + [f"- {w}" for w in warnings] + [""]

    lines += ["## Blocks", "",
              "| block | anchored | shifts | χ²/n block fit | χ²/n calibration |",
              "|---|---|---|---|---|"]
    for i, b in enumerate(cal.blocks):
        c_block, n = block_fits[i].chi2()
        c_cal, _ = cal.chi2(block=i)
        anchored = "yes" if i in cal.anchor_values else "no"
        lines.append(f"| {b.name} | {anchored} | {n} | {c_block / n:.2f} | {c_cal / n:.2f} |")
    lines.append("")

    lines += ["## Resonances (calibration fit)", "", "| resonance | shifts | χ²/n |", "|---|---|---|"]
    for o in cal.observations:
        c, n = cal.chi2(label=o.label)
        lines.append(f"| {o.label} | {n} | {c / n:.2f} |")
    lines.append("")

    lines += ["## pKa parameters", "",
              "| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | note |",
              "|---|---|---|---|---|---|---|"]
    dominated = {(k, s) for k, s, _ in cal.restraint_dominated()}
    for k in sorted({o.label.split("_")[1] for o in cal.observations}, key=str.lower):
        for site in range(1, cal.buffers[k].nsites + 1):
            if k == cal.anchor.buffer and site == cal.anchor.site:
                lines.append(f"| {k} | {site} | anchor | | | | |")
                continue
            note = "restraint-dominated" if (k, site) in dominated else ""
            lines.append(f"| {k} | {site} | " + " | ".join(_fmt(cal.term((t, k, site))) for t in ("pKa0", "dH", "dCp", "b"))
                         + f" | {note} |")
    lines += ["", f"T0 = {settings.T0} K. Uncertainties assume the noise levels in settings.py "
              "and are not scaled by χ²/n.", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Plots
# ---------------------------------------------------------------------------

def plot_buffer(path, key, calibration, block_fits):
    """Shifts against pH for every resonance of a buffer, in every block.

    Points: observed shifts at the calibration-fit pH. Solid lines: calibration
    model. Dashed lines: that block's own fit. Lower panels: calibration residuals.
    """
    cal = calibration
    obs = [o for o in cal.observations if o.label.split("_")[1] == key]
    if not obs:
        return
    fig, axes = plt.subplots(2, len(obs), figsize=(3.6 * len(obs), 4.6), squeeze=False,
                             gridspec_kw={"height_ratios": [3, 1]}, sharex="col")
    residuals = dict(zip([o.label for o in cal.observations], cal.normalised_residuals))
    for c, o in enumerate(obs):
        top, bottom = axes[0, c], axes[1, c]
        for i, b in enumerate(cal.blocks):
            keep = o.block == i
            if not keep.any():
                continue
            colour = COLOURS[i % len(COLOURS)]
            pH = cal.x[o.ph_index[keep]]
            grid = np.linspace(pH.min() - 0.5, pH.max() + 0.5, 300)
            top.plot(pH, o.value[keep], "o", ms=3.5, color=colour, label=b.name)
            top.plot(grid, cal.curve(o.label, grid, b.temperature, b.ionic_strength), "-", lw=1.2, color=colour)
            bf = block_fits[i]
            top.plot(grid, bf.curve(o.label, grid, b.temperature, b.ionic_strength), "--", lw=1, color=colour)
            bottom.plot(pH, residuals[o.label][keep] * o.noise, "o", ms=3, color=colour)
        bottom.axhline(0, color="#999", lw=0.8)
        top.set_title(o.label, fontsize=9)
        top.set_ylabel("δ (ppm)", fontsize=8)
        bottom.set_ylabel("residual (ppm)", fontsize=8)
        bottom.set_xlabel("pH", fontsize=8)
        _style(top), _style(bottom)
    axes[0, 0].legend(fontsize=7, frameon=False)
    fig.suptitle(cal.buffers[key].name, fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_ph(path, dataset, calibration, block_fits):
    """For one dataset: NMR pH minus the electrode (or nominal) pH, and the
    difference between each block's own fit and the calibration fit."""
    cal = calibration
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6))
    for i, b in enumerate(cal.blocks):
        if b.dataset != dataset.name:
            continue
        colour = COLOURS[i % len(COLOURS)]
        rows = [(s, b.samples[s], cal.pH(i, s), block_fits[i].pH(0, s)) for s in range(len(b.samples))
                if cal.pH(i, s) is not None]
        reference = dataset.electrode_pH if dataset.electrode_pH is not None else None
        x = [r[1] for r in rows]
        if reference is not None:
            ref = [reference[r[1] - 1] for r in rows]
            label = "electrode"
        else:
            ref = [b.nominal_pH[r[0]] for r in rows]
            label = "nominal"
        a1.plot(x, [r[2][0] - e for r, e in zip(rows, ref)], "o-", ms=3, lw=0.8, color=colour, label=b.name)
        a2.plot(x, [r[3][0] - r[2][0] for r in rows], "o-", ms=3, lw=0.8, color=colour, label=b.name)
    a1.axhline(0, color="#999", lw=0.8)
    a2.axhline(0, color="#999", lw=0.8)
    a1.set_xlabel("sample", fontsize=8)
    a1.set_ylabel(f"NMR pH − {label} pH", fontsize=8)
    a2.set_xlabel("sample", fontsize=8)
    a2.set_ylabel("block fit pH − calibration pH", fontsize=8)
    for a in (a1, a2):
        _style(a)
    a1.legend(fontsize=7, frameon=False)
    fig.suptitle(dataset.name, fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Calibration file
# ---------------------------------------------------------------------------

def calibration_file(path, solvent, calibration, datasets):
    cal = calibration
    out = {
        "solvent": solvent,
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "T0_K": settings.T0,
        "anchor": {"buffer": cal.anchor.buffer, "site": cal.anchor.site, "source": cal.anchor.source,
                   "table": [[float(T), float(I), float(cal.anchor.pka_table[a, c])]
                             for a, T in enumerate(cal.anchor.temperatures)
                             for c, I in enumerate(cal.anchor.ionic_strengths)]},
        "datasets": [d.name for d in datasets],
        "buffers": {},
    }
    for k in sorted({o.label.split("_")[1] for o in cal.observations}, key=str.lower):
        buf = cal.buffers[k]
        where = [i for i, b in enumerate(cal.blocks) if any(l.split("_")[1] == k for l in b.shifts)]
        Ts = [cal.blocks[i].temperature for i in where]
        Is = [cal.blocks[i].ionic_strength for i in where]
        sites = []
        for site in range(1, buf.nsites + 1):
            if k == cal.anchor.buffer and site == cal.anchor.site:
                sites.append({"site": site, "anchor": True})
                continue
            terms = {t: list(map(float, cal.term((t, k, site)))) for t in ("pKa0", "dH", "dCp", "b")
                     if cal.term((t, k, site)) is not None}
            sites.append({"site": site, "protonated_charge": buf.site_charge(site), "terms": terms})
        resonances = {}
        for label in sorted(buf.resonances):
            if not any(o.label == label for o in cal.observations):
                continue
            states = [{t: list(map(float, cal.term((t, label, j)))) for t in ("delta0", "aT", "aI")
                       if cal.term((t, label, j)) is not None} for j in range(buf.nsites + 1)]
            resonances[label] = {"nucleus": buf.resonances[label].nucleus, "states": states}
        out["buffers"][k] = {"name": buf.name, "smiles": buf.smiles, "protonated_charge": buf.charge,
                             "validity": {"temperature_K": [min(Ts), max(Ts)], "ionic_strength_M": [min(Is), max(Is)]},
                             "sites": sites, "resonances": resonances}
    Path(path).write_text(json.dumps(out, indent=2, ensure_ascii=False))
