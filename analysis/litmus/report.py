"""Outputs: summary, plots and the calibration file."""
import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

from . import settings

COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
OUTLIER = "#ec4647"
# diverging: blue (peak implies lower pH) - white - orange (peak implies higher pH)
DISCREPANCY = LinearSegmentedColormap.from_list("discrepancy", ["#1757ac", "#84b9f3", "#f7f7f7", "#f7a77d", "#c2461a"])


def _style(ax):
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=8)


def _fmt(value_err):
    if value_err is None:
        return ""
    v, e = value_err
    return f"{v:.4g} ± {e:.2g}"


def _median_abs(values):
    values = [abs(v) for v in values if np.isfinite(v)]
    return float(np.median(values)) if values else float("nan")


def _ranges(samples):
    """[9, 10, 11, 14] -> '9-11, 14'."""
    out, start, prev = [], None, None
    for s in sorted(samples) + [None]:
        if start is None:
            start = prev = s
        elif s is not None and s == prev + 1:
            prev = s
        else:
            out.append(f"{start}" if start == prev else f"{start}-{prev}")
            start = prev = s
    return ", ".join(out)


def discrepancy_plot_name(block):
    return f"plots/check-{block.dataset}-{block.temperature:g}K-{block.ionic_strength:g}M.png"


def removal_plot_name(block):
    return f"plots/removal-{block.dataset}-{block.temperature:g}K-{block.ionic_strength:g}M.png"


# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------

def summary(solvent, calibration, block_fits, diagnoses, warnings, plots):
    """Markdown summary: short text, the figures carry the detail."""
    cal = calibration
    points = cal.points()
    several = len(cal.blocks) > 1
    lines = [f"# Calibration: {solvent}", "",
             f"Anchor: {cal.anchor.buffer} pKa {cal.anchor.site} (source: {cal.anchor.source or 'not given'}).", ""]

    # -- blocks -----------------------------------------------------------------
    header = "| block | anchored | shifts | outliers | median pH discrepancy |"
    rule = "|---|---|---|---|---|"
    if several:
        header += " block alone vs joint fit: largest pH difference |"
        rule += "---|"
    lines += ["## Blocks", "", header, rule]
    for i, b in enumerate(cal.blocks):
        mine = [p for p in points if p["block"] == i]
        row = (f"| {b.name} | {'yes' if i in cal.anchor_values else 'no'} | {len(mine)} | "
               f"{sum(p['outlier'] for p in mine)} | {_median_abs([p['dpH'] for p in mine]):.3f} |")
        if several:
            diffs = [abs(block_fits[i].pH(0, s)[0] - cal.pH(i, s)[0]) for s in range(len(b.samples))
                     if cal.pH(i, s) is not None and block_fits[i].pH(0, s) is not None
                     and cal.pH(i, s)[1] < settings.UNDETERMINED_PH_ERR]
            row += f" {max(diffs, default=float('nan')):.3f} |"
        lines.append(row)
    lines += ["", "pH discrepancy: how far, in pH units, a peak disagrees with its sample's fitted pH "
              f"(residual ÷ dδ/dpH). Outlier: pH discrepancy above {settings.OUTLIER_PH}, or residual "
              f"above {settings.OUTLIER_SCALE:g}x the typical residual of that nucleus.", ""]

    # -- checks ----------------------------------------------------------------
    lines += ["## Checks", ""]
    for d in diagnoses:
        b = d.block
        lines += [f"### {b.name}", "", f"![check]({discrepancy_plot_name(b)})", "",
                  f"![removal]({removal_plot_name(b)})", ""]
        entries = []
        if d.recommended:
            lines.append(f"**Check {d.recommended} first.** It is the only peak whose removal clearly improves the "
                         "others, so outliers in other peaks may just be its side effects. Fix it, then re-run.")
            if d.transition:
                entries.append(f'  {{ label = "{d.recommended}", samples = {d.transition}, reason = "..." }},'
                               f'  # transition only, samples {_ranges(d.transition)}')
                entries.append(f'  # {{ label = "{d.recommended}", reason = "..." }},  # or the whole peak')
            else:
                entries.append(f'  {{ label = "{d.recommended}", reason = "..." }},')
        elif d.samples or d.points:
            lines.append("No single peak stands out. Outlying points are ringed in the figure; check them "
                         "in the spectra.")
            for sample, _ in d.samples:
                entries.append(f'  # {{ sample = {sample}, reason = "..." }},  # peaks of several buffers outlying')
            by_label = {}
            for p in d.points:
                by_label.setdefault(p["label"], []).append(p["sample"])
            for label, samples in sorted(by_label.items()):
                entries.append(f'  # {{ label = "{label}", samples = {sorted(samples)}, reason = "..." }},')
        else:
            lines.append("No problems found.")
        lines.append("")
        if entries:
            lines += [f"To exclude, add to this block in `data/datasets/{b.dataset}/dataset.toml` "
                      "(uncomment what you have checked, and give the reason):", "",
                      "```toml", "exclude = ["] + entries + ["]", "```", ""]

    if warnings:
        lines += ["## Warnings", ""] + [f"- {w}" for w in warnings] + [""]

    # -- parameters ------------------------------------------------------------------
    lines += ["## pKa parameters", "",
              "| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |",
              "|---|---|---|---|---|---|---|"]
    poor = {(k, s) for k, s, _ in cal.restraint_dominated()}
    for k in sorted({o.label.split("_")[1] for o in cal.observations}, key=str.lower):
        for site in range(1, cal.buffers[k].nsites + 1):
            if k == cal.anchor.buffer and site == cal.anchor.site:
                lines.append(f"| {k} | {site} | anchor | | | | |")
                continue
            note = "poorly determined by data" if (k, site) in poor else ""
            lines.append(f"| {k} | {site} | " + " | ".join(_fmt(cal.term((t, k, site))) for t in ("pKa0", "dH", "dCp", "b"))
                         + f" | {note} |")
    lines += ["", f"T0 = {settings.T0} K. Uncertainties use the observed scatter of the residuals.", ""]

    if plots:
        caption = "Points: observed shifts at the fitted pH; outliers in red. Lines: fit."
        if several:
            caption = "Points: observed shifts at the joint-fit pH; outliers in red. Solid: joint fit. Dashed: each block alone."
        lines += ["## Plots", "", caption, ""] + [f"![{Path(p).stem}](plots/{Path(p).name})" for p in plots] + [""]
    return "\n".join(lines)


def points_file(path, calibration):
    """Every shift with its residual, pH discrepancy and outlier flag, as CSV."""
    cal = calibration
    rows = ["block,sample,label,nucleus,pH,residual_ppb,pH_discrepancy,outlier"]
    for p in cal.points():
        rows.append(f"{cal.blocks[p['block']].name},{p['sample']},{p['label']},{p['nucleus']},"
                    f"{p['pH']:.4f},{1000 * p['residual']:.2f},{p['dpH']:.4f},{p['outlier']}")
    Path(path).write_text("\n".join(rows) + "\n")


# ---------------------------------------------------------------------------
# Plots
# ---------------------------------------------------------------------------

def plot_discrepancy(path, fit, block):
    """Map of pH discrepancies for one block: one row per peak, one column per
    sample. Colour: pH implied by that peak minus the sample's fitted pH. Grey:
    the peak is not pH-sensitive there. Ringed: outlier."""
    b = fit.blocks[block]
    pts = [p for p in fit.points() if p["block"] == block]
    labels = sorted({p["label"] for p in pts}, key=lambda l: (l.split("_")[1].lower(), l))
    samples = b.samples
    grid = np.full((len(labels), len(samples)), np.nan)
    insensitive = np.zeros_like(grid, dtype=bool)
    rows, cols = {l: r for r, l in enumerate(labels)}, {s: c for c, s in enumerate(samples)}
    for p in pts:
        r, c = rows[p["label"]], cols[p["sample"]]
        grid[r, c] = p["dpH"]
        insensitive[r, c] = not np.isfinite(p["dpH"])

    limit = 0.1
    norm = matplotlib.colors.Normalize(-limit, limit)
    image = np.ones((len(labels), len(samples), 4))                       # white: no shift
    image[insensitive] = matplotlib.colors.to_rgba("#d4d4d4")             # grey: not pH-sensitive
    sensitive = np.isfinite(grid)
    image[sensitive] = DISCREPANCY(norm(np.clip(grid[sensitive], -limit, limit)))
    fig, ax = plt.subplots(figsize=(0.26 * len(samples) + 2.8, 0.24 * len(labels) + 1.6))
    ax.imshow(image, aspect="auto", interpolation="nearest")
    for p in pts:
        if p["outlier"]:
            ax.plot(cols[p["sample"]], rows[p["label"]], "o", ms=7, mfc="none", mec="black", mew=1.2)
    ax.set_yticks(range(len(labels)), labels, fontsize=7)
    ax.set_xticks(range(len(samples)), samples, fontsize=7)
    ax.set_xlabel("sample", fontsize=8)
    ax.tick_params(length=0)
    for side in ax.spines.values():
        side.set_visible(False)
    bar = fig.colorbar(matplotlib.cm.ScalarMappable(norm, DISCREPANCY), ax=ax, fraction=0.03, pad=0.02, extend="both")
    bar.set_label("pH from this peak − fitted pH", fontsize=8)
    bar.ax.tick_params(labelsize=7)
    ax.set_title(f"{b.name}   (grey: not pH-sensitive; white: no peak; ringed: outlier)", fontsize=9, loc="left")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_removal(path, diagnosis):
    """One bar per peak: how much better the other peaks agree when this peak is
    removed and the block refitted (fall in their mean pH discrepancy, %).

    A single clear bar means that peak drags the pH scale or a shared pKa, and
    outliers in other peaks may only be side effects of it."""
    d = diagnosis
    if not d.trials:
        return
    trials = sorted(d.trials, key=lambda t: 1 - t[2] / t[1])
    labels = [t[0] for t in trials]
    gain = [100 * (1 - t[2] / t[1]) for t in trials]
    colours = [COLOURS[1] if l == d.recommended else (COLOURS[0] if g > 0 else "#bbbbbb")
               for l, g in zip(labels, gain)]
    fig, ax = plt.subplots(figsize=(6, 0.22 * len(labels) + 1.3))
    ax.barh(labels, gain, color=colours, height=0.7)
    ax.axvline(0, color="#555", lw=0.8)
    ax.set_xlabel("improvement in the other peaks when this peak is removed (%)", fontsize=8)
    ax.set_title(f"{d.block.name}: which peak is distorting the others?", fontsize=9, loc="left")
    _style(ax)
    ax.tick_params(axis="y", labelsize=7)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_buffer(path, key, calibration, block_fits):
    """Shifts against pH for every resonance of a buffer, in every block, with
    residuals (ppb) below. Outliers are drawn in red."""
    cal = calibration
    obs = [o for o in cal.observations if o.label.split("_")[1] == key]
    if not obs:
        return
    several = len(cal.blocks) > 1
    outliers = {(p["block"], p["label"], p["sample"]) for p in cal.points() if p["outlier"]}
    residuals = dict(zip([o.label for o in cal.observations], cal.normalised_residuals))
    fig, axes = plt.subplots(2, len(obs), figsize=(3.6 * len(obs), 4.6), squeeze=False,
                             gridspec_kw={"height_ratios": [3, 1]}, sharex="col")
    for c, o in enumerate(obs):
        top, bottom = axes[0, c], axes[1, c]
        for i, b in enumerate(cal.blocks):
            keep = o.block == i
            if not keep.any():
                continue
            colour = COLOURS[i % len(COLOURS)]
            pH = cal.x[o.ph_index[keep]]
            res = 1000 * residuals[o.label][keep] * o.noise
            bad = np.array([(i, o.label, b.samples[s]) in outliers for s in o.spectrum[keep]])
            grid = np.linspace(pH.min() - 0.5, pH.max() + 0.5, 300)
            top.plot(pH[~bad], o.value[keep][~bad], "o", ms=3.5, color=colour, label=b.name)
            top.plot(pH[bad], o.value[keep][bad], "o", ms=4.5, color=OUTLIER)
            top.plot(grid, cal.curve(o.label, grid, b.temperature, b.ionic_strength), "-", lw=1.2, color=colour)
            if several:
                top.plot(grid, block_fits[i].curve(o.label, grid, b.temperature, b.ionic_strength), "--", lw=1, color=colour)
            bottom.plot(pH[~bad], res[~bad], "o", ms=3, color=colour)
            bottom.plot(pH[bad], res[bad], "o", ms=4, color=OUTLIER)
        bottom.axhline(0, color="#999", lw=0.8)
        top.set_title(o.label, fontsize=9)
        top.set_ylabel("δ (ppm)", fontsize=8)
        bottom.set_ylabel("residual (ppb)", fontsize=8)
        bottom.set_xlabel("pH", fontsize=8)
        _style(top), _style(bottom)
    if several:
        axes[0, 0].legend(fontsize=7, frameon=False)
    fig.suptitle(cal.buffers[key].name, fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_ph(path, dataset, calibration):
    """Fitted pH against the electrode readings (or, if none are given, the nominal
    pH from peaktrack) for every block of one dataset. Hollow points: samples whose
    pH is undetermined."""
    cal = calibration
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4))
    reference_name = "electrode" if dataset.electrode_pH is not None else "nominal"
    lo, hi = np.inf, -np.inf
    for i, b in enumerate(cal.blocks):
        if b.dataset != dataset.name:
            continue
        colour = COLOURS[i % len(COLOURS)]
        for s, sample in enumerate(b.samples):
            fitted = cal.pH(i, s)
            if fitted is None:
                continue
            ref = dataset.electrode_pH[sample - 1] if dataset.electrode_pH is not None else b.nominal_pH[s]
            undetermined = fitted[1] > settings.UNDETERMINED_PH_ERR
            style = dict(ms=4, color=colour, mfc="white" if undetermined else colour)
            a1.plot(ref, fitted[0], "o", **style)
            a2.plot(ref, fitted[0] - ref, "o", **style)
            lo, hi = min(lo, ref, fitted[0]), max(hi, ref, fitted[0])
        a1.plot([], [], "o", ms=4, color=colour, label=b.name)
    a1.plot([lo, hi], [lo, hi], color="#999", lw=0.8)
    a2.axhline(0, color="#999", lw=0.8)
    a1.set_xlabel(f"{reference_name} pH", fontsize=8)
    a1.set_ylabel("fitted pH", fontsize=8)
    a2.set_xlabel(f"{reference_name} pH", fontsize=8)
    a2.set_ylabel(f"fitted − {reference_name} pH", fontsize=8)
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
