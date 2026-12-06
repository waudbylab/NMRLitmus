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


CONSISTENCY_PLOT = "consistency.png"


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
    lines += ["## Blocks", "", "| block | anchored | shifts | outliers | median pH discrepancy |", "|---|---|---|---|---|"]
    for i, b in enumerate(cal.blocks):
        mine = [p for p in points if p["block"] == i]
        lines.append(f"| {b.name} | {'yes' if i in cal.anchor_values else 'no'} | {len(mine)} | "
                     f"{sum(p['outlier'] for p in mine)} | {_median_abs([p['dpH'] for p in mine]):.3f} |")
    lines += ["", "pH discrepancy: how far, in pH units, a peak disagrees with its sample's fitted pH "
              f"(residual ÷ dδ/dpH). Outlier: pH discrepancy above {settings.OUTLIER_PH}, or residual "
              f"above {settings.OUTLIER_SCALE:g}x the typical residual of that nucleus.", ""]
    if several:
        lines += [f"![consistency](plots/{CONSISTENCY_PLOT})", "",
                  "Each block fitted alone, compared with the joint fit. Points far from zero with small error "
                  "bars mean the block disagrees with the others; large error bars at the ends of the pH range "
                  "mean the block alone cannot fix the pH there.", ""]

    # -- checks ----------------------------------------------------------------
    lines += ["## Checks", ""]
    for d in diagnoses:
        b = d.block
        lines += [f"### {b.name}", "", f"![check]({discrepancy_plot_name(b)})", ""]
        if d.trials:
            lines += [f"![removal]({removal_plot_name(b)})", ""]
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


def _temperature_colours(blocks):
    """One colour per temperature, cool to warm (sequential, no red, which marks outliers)."""
    temps = sorted({b.temperature for b in blocks})
    ramp = plt.get_cmap("viridis")
    return {t: ramp(0.85 * n / max(1, len(temps) - 1)) for n, t in enumerate(temps)}


def plot_buffer(path, key, calibration, block_fits):
    """Shifts against pH for every resonance of a buffer (columns). One row of
    curves per ionic strength, coloured by temperature, and residuals (ppb) for
    all blocks in the bottom row. Outliers are drawn in red. With several
    blocks, dashed lines show each block fitted alone."""
    cal = calibration
    obs = [o for o in cal.observations if o.label.split("_")[1] == key]
    if not obs:
        return
    several = len(cal.blocks) > 1
    strengths = sorted({b.ionic_strength for b in cal.blocks})
    colour_of = _temperature_colours(cal.blocks) if several else {cal.blocks[0].temperature: COLOURS[0]}
    outliers = {(p["block"], p["label"], p["sample"]) for p in cal.points() if p["outlier"]}
    residuals = dict(zip([o.label for o in cal.observations], cal.normalised_residuals))
    rows = len(strengths) + 1
    fig, axes = plt.subplots(rows, len(obs), figsize=(3.6 * len(obs), 2.4 * len(strengths) + 1.6), squeeze=False,
                             gridspec_kw={"height_ratios": [3] * len(strengths) + [1.4]}, sharex="col")
    for c, o in enumerate(obs):
        bottom = axes[-1, c]
        for i, b in enumerate(cal.blocks):
            keep = o.block == i
            if not keep.any():
                continue
            top = axes[strengths.index(b.ionic_strength), c]
            colour = colour_of[b.temperature]
            pH = cal.x[o.ph_index[keep]]
            res = 1000 * residuals[o.label][keep] * o.noise
            bad = np.array([(i, o.label, b.samples[s]) in outliers for s in o.spectrum[keep]])
            grid = np.linspace(pH.min() - 0.5, pH.max() + 0.5, 300)
            top.plot(pH[~bad], o.value[keep][~bad], "o", ms=3, color=colour)
            top.plot(pH[bad], o.value[keep][bad], "o", ms=4.5, color=OUTLIER)
            top.plot(grid, cal.curve(o.label, grid, b.temperature, b.ionic_strength), "-", lw=1.2, color=colour)
            if several:
                top.plot(grid, block_fits[i].curve(o.label, grid, b.temperature, b.ionic_strength), "--", lw=0.9, color=colour)
            bottom.plot(pH[~bad], res[~bad], "o", ms=2.5, color=colour)
            bottom.plot(pH[bad], res[bad], "o", ms=4, color=OUTLIER)
        bottom.axhline(0, color="#999", lw=0.8)
        axes[0, c].set_title(o.label, fontsize=9)
        bottom.set_xlabel("pH", fontsize=8)
        for r in range(rows):
            _style(axes[r, c])
    for r, I in enumerate(strengths):
        axes[r, 0].set_ylabel(f"δ (ppm), {I:g} M" if several else "δ (ppm)", fontsize=8)
    axes[-1, 0].set_ylabel("residual (ppb)", fontsize=8)
    if several:
        for t, colour in colour_of.items():
            axes[0, 0].plot([], [], "-", color=colour, label=f"{t:g} K")
        axes[0, 0].legend(fontsize=7, frameon=False)
    fig.suptitle(cal.buffers[key].name, fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_pka(path, key, calibration, block_fits):
    """Apparent pKa of each site against temperature: points from each block
    fitted alone (with uncertainties), lines from the joint fit, coloured by
    ionic strength. Shows whether the fitted T and I dependence describes the
    blocks. Only drawn when there are several blocks."""
    cal = calibration
    buf = cal.buffers[key]
    strengths = sorted({b.ionic_strength for b in cal.blocks})
    temps = [b.temperature for b in cal.blocks]
    grid = np.linspace(min(temps) - 3, max(temps) + 3, 100)
    poor = {(k, s) for k, s, _ in cal.restraint_dominated()}
    fig, axes = plt.subplots(1, buf.nsites, figsize=(3.4 * buf.nsites, 3.2), squeeze=False)
    for site, ax in zip(range(1, buf.nsites + 1), axes[0]):
        anchored = key == cal.anchor.buffer and site == cal.anchor.site
        for n, I in enumerate(strengths):
            colour = COLOURS[n % 7]
            ax.plot(grid, [cal.site_pka(key, site, T, I) for T in grid], "-", lw=1.2, color=colour, label=f"{I:g} M")
            if anchored:
                continue
            for i, b in enumerate(cal.blocks):
                f = block_fits[i]
                if b.ionic_strength != I or ("pKa0", key, site) not in f.parameters.index:
                    continue
                if not any(l.split("_")[1] == key for l in b.shifts):
                    continue
                ax.errorbar(b.temperature, f.site_pka(key, site, b.temperature, I),
                            yerr=f.term(("pKa0", key, site))[1], fmt="o", ms=3.5, lw=0.8, color=colour)
        note = " (anchor table)" if anchored else " (poorly determined by data)" if (key, site) in poor else ""
        ax.set_title(f"site {site}{note}", fontsize=9)
        ax.set_xlabel("T (K)", fontsize=8)
        ax.set_ylabel("apparent pKa", fontsize=8)
        _style(ax)
    axes[0, 0].legend(fontsize=7, frameon=False)
    fig.suptitle(f"{buf.name}: points, each block alone; lines, joint fit", fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_consistency(path, calibration, block_fits):
    """For each block: its pH fitted alone minus its pH in the joint fit, against
    the joint-fit pH. One panel per block, rows by ionic strength, columns by
    temperature. Error bars: uncertainty of the block-alone pH."""
    cal = calibration
    temps = sorted({b.temperature for b in cal.blocks})
    strengths = sorted({b.ionic_strength for b in cal.blocks})
    fig, axes = plt.subplots(len(strengths), len(temps), figsize=(2.6 * len(temps) + 0.6, 2.0 * len(strengths) + 0.8),
                             squeeze=False, sharex=True, sharey=True)
    for i, b in enumerate(cal.blocks):
        ax = axes[strengths.index(b.ionic_strength), temps.index(b.temperature)]
        both = [(cal.pH(i, s), block_fits[i].pH(0, s)) for s in range(len(b.samples))]
        both = [(joint, own) for joint, own in both if joint is not None and own is not None]
        x = np.array([j[0] for j, _ in both])
        y = np.array([o[0] - j[0] for j, o in both])
        e = np.array([o[1] for _, o in both])
        ax.axhline(0, color="#999", lw=0.8)
        ax.errorbar(x, np.clip(y, -0.5, 0.5), yerr=np.minimum(e, 1), fmt="o", ms=3, lw=0.8, color=COLOURS[0])
        ax.set_title(f"{b.temperature:g} K, {b.ionic_strength:g} M", fontsize=8)
        _style(ax)
    for ax in axes[:, 0]:
        ax.set_ylabel("alone − joint", fontsize=8)
    for ax in axes[-1, :]:
        ax.set_xlabel("joint-fit pH", fontsize=8)
    axes[0, 0].set_ylim(-0.5, 0.5)
    fig.suptitle("pH from each block alone minus joint fit (clipped at ±0.5)", fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_ph(path, dataset, calibration):
    """Fitted pH against the electrode readings (or, where none are given, the
    nominal pH from peaktrack) for every block of one dataset. Hollow points:
    samples whose pH is undetermined."""
    cal = calibration
    mine = [(i, b) for i, b in enumerate(cal.blocks) if b.dataset == dataset.name]
    electrode = all(b.electrode_pH is not None for _, b in mine)
    name = "electrode" if electrode else "nominal"
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4))
    lo, hi = np.inf, -np.inf
    for n, (i, b) in enumerate(mine):
        colour = COLOURS[n % len(COLOURS)]
        for s in range(len(b.samples)):
            fitted = cal.pH(i, s)
            if fitted is None:
                continue
            ref = b.electrode_pH[s] if electrode else b.nominal_pH[s]
            style = dict(ms=4, color=colour, mfc="white" if fitted[1] > settings.UNDETERMINED_PH_ERR else colour)
            a1.plot(ref, fitted[0], "o", **style)
            a2.plot(ref, fitted[0] - ref, "o", **style)
            lo, hi = min(lo, ref, fitted[0]), max(hi, ref, fitted[0])
        a1.plot([], [], "o", ms=4, color=colour, label=f"{b.temperature:g} K, {b.ionic_strength:g} M")
    a1.plot([lo, hi], [lo, hi], color="#999", lw=0.8)
    a2.axhline(0, color="#999", lw=0.8)
    a1.set_xlabel(f"{name} pH", fontsize=8)
    a1.set_ylabel("fitted pH", fontsize=8)
    a2.set_xlabel(f"{name} pH", fontsize=8)
    a2.set_ylabel(f"fitted − {name} pH", fontsize=8)
    for a in (a1, a2):
        _style(a)
    a1.legend(fontsize=7, frameon=False, ncol=2 if len(mine) > 6 else 1)
    fig.suptitle(dataset.name, fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Calibration file
# ---------------------------------------------------------------------------

def _pair(value_err):
    return [round(float(value_err[0]), 6), round(float(value_err[1]), 6)]


def _range(values):
    return {"min": round(float(min(values)), 3), "max": round(float(max(values)), 3)}


def database_entries(solvent, calibration, datasets):
    """The calibration of one solvent in the form the web app reads.

    One "sample" per solvent (the whole calibration, with every author), and
    one buffer entry per buffer. Each pKa carries the parameters of
    model.apparent_pka; the anchor site carries its table instead. Limiting
    shifts are referenced to T0 and I = 0.
    """
    cal = calibration
    sample_id = f"nmrlitmus_{solvent}"
    authors = []
    for d in datasets:
        for a in d.metadata.get("authors", []):
            if a.get("name") not in [x.get("name") for x in authors]:
                authors.append(a)
    blocks_T = [b.temperature for b in cal.blocks]
    blocks_I = [b.ionic_strength for b in cal.blocks]
    determined = [cal.x[j] for j in range(len(cal.x)) if cal.parameters.names[j][0] == "pH"
                  and cal.term(cal.parameters.names[j])[1] < settings.UNDETERMINED_PH_ERR]
    sample = {
        "sample_id": sample_id, "solvent": solvent, "authors": authors,
        "datasets": [{"name": d.name, "title": d.metadata.get("title", ""),
                      "date_measured": d.metadata.get("date_measured", "")} for d in datasets],
        "reference_temperature_K": settings.T0, "reference_ionic_strength_M": 0.0,
        "measurement_ranges": {"pH": _range(determined), "temperature_K": _range(blocks_T),
                               "ionic_strength_M": _range(blocks_I)},
        "raw_data_repository": {"url": "https://github.com/waudbylab/NMRLitmus/tree/main/data/datasets"},
    }
    poor = {(k, site) for k, site, _ in cal.restraint_dominated()}
    buffers = []
    for k in sorted({o.label.split("_")[1] for o in cal.observations}, key=str.lower):
        buf = cal.buffers[k]
        mine = [o for o in cal.observations if o.label.split("_")[1] == k]
        where = sorted({int(i) for o in mine for i in o.block})
        pHs = [cal.x[j] for o in mine for j in o.ph_index if cal.term(cal.parameters.names[j])[1] < settings.UNDETERMINED_PH_ERR]
        sites = []
        for site in range(1, buf.nsites + 1):
            entry = {"pKa_index": site, "protonated_charge": buf.site_charge(site)}
            if k == cal.anchor.buffer and site == cal.anchor.site:
                entry["pKa"] = [round(float(cal.anchor.pka(settings.T0, 0.0)[0]), 6), 0.0]
                entry["anchor"] = {"source": cal.anchor.source,
                                   "temperature_K": [float(T) for T in cal.anchor.temperatures],
                                   "ionic_strength_M": [float(I) for I in cal.anchor.ionic_strengths],
                                   "pKa": [[float(v) for v in row] for row in cal.anchor.pka_table]}
            else:
                entry["pKa"] = _pair(cal.term(("pKa0", k, site)))
                for term, key in (("dH", "dH_kJ_mol"), ("dCp", "dCp_kJ_mol_K"), ("b", "b_per_M")):
                    if cal.term((term, k, site)) is not None:
                        entry[key] = _pair(cal.term((term, k, site)))
                entry["poorly_determined"] = (k, site) in poor
            sites.append(entry)
        shifts = {}
        for label in sorted({o.label for o in mine}):
            states = []
            for j in range(buf.nsites + 1):
                state = {"ionisation_state": j, "shift_ppm": _pair(cal.term(("delta0", label, j)))}
                for term, key in (("aT", "temperature_coefficient_ppm_per_K"), ("aI", "ionic_strength_coefficient_ppm_per_M")):
                    if cal.term((term, label, j)) is not None:
                        state[key] = _pair(cal.term((term, label, j)))
                states.append(state)
            res = buf.resonances[label]
            shifts.setdefault(res.nucleus, []).append(
                {"resonance_id": label, "description": res.description, "limiting_shifts": states})
        buffers.append({
            "buffer_id": f"{k}_{solvent}", "buffer_name": buf.name, "shorthand_name": k, "smiles": buf.smiles,
            "sample_id": sample_id, "ionisation_states": buf.nsites + 1, "protonated_charge": buf.charge,
            "notes": buf.notes,
            "measurement_ranges": {"pH": _range(pHs) if pHs else None,
                                   "temperature_K": _range([blocks_T[i] for i in where]),
                                   "ionic_strength_M": _range([blocks_I[i] for i in where])},
            "pKa_parameters": sites, "chemical_shifts": shifts})
    return sample, buffers


def database_file(path, entries, version):
    """Write the web app's database.json from database_entries of each solvent."""
    out = {"database_version": version,
           "last_updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "T0_K": settings.T0,
           "samples": [sample for sample, _ in entries],
           "buffers": [b for _, buffers in entries for b in buffers]}
    Path(path).write_text(json.dumps(out, indent=1, ensure_ascii=False))


# ---------------------------------------------------------------------------
# HTML pages (served with the web app under report/)
# ---------------------------------------------------------------------------

_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{root}docs/shared.css">
<style>
  main {{ max-width: 1100px; margin: 0 auto; padding: 1rem 1.5rem 4rem; }}
  main img {{ max-width: 100%; height: auto; display: block; margin: 0.5rem 0 1rem; }}
  main table {{ border-collapse: collapse; font-size: 0.9rem; margin: 0.5rem 0 1rem; }}
  main th, main td {{ border-bottom: 1px solid #ddd; padding: 0.25rem 0.6rem; text-align: left; }}
  main pre {{ background: #f5f5f5; padding: 0.75rem; overflow-x: auto; font-size: 0.85rem; }}
  .build {{ color: #666; font-size: 0.85rem; }}
</style>
</head>
<body>
<div class="page-container">
<nav class="app-nav">
  <a href="{root}">Home</a>
  <a href="{root}docs/index.html">Theory</a>
  <a href="{root}docs/buffers.html">Reference data</a>
  <a href="{root}report/index.html" class="active">Calibration report</a>
  <a href="{root}docs/contribute.html">Contributing</a>
</nav>
<main>
{body}
</main>
</div>
</body>
</html>
"""


def report_page(path, markdown_text, title, root="../../"):
    """Write a markdown report as a standalone HTML page. root is the path from
    the page to the site root."""
    import markdown
    body = markdown.markdown(markdown_text, extensions=["tables", "fenced_code"])
    Path(path).write_text(_PAGE.format(title=title, root=root, body=body))


def report_index(path, solvents, build_info):
    """The report landing page: one link per solvent and where the build came from."""
    lines = ["# Calibration report", "",
             "Fitted in the repository from the raw data in `data/datasets/`. One page per solvent.", ""]
    lines += [f"- [{s}]({s}/index.html)" for s in solvents]
    lines += ["", f'<p class="build">{build_info}</p>']
    report_page(path, "\n".join(lines), "Calibration report", root="../")
