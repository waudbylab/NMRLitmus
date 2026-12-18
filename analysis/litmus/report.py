"""Outputs: summary, plots and the calibration file."""
import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from . import settings
from .model import apparent_pka, limiting_shift

COLOURS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
OUTLIER = "#ec4647"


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


def buffer_keys(calibration):
    return sorted({o.label.split("_")[1] for o in calibration.observations}, key=str.lower)


def outlier_section(key, calibration, points):
    """Markdown: table of possible outliers of one buffer, and the lines that would
    exclude them, grouped by dataset and block."""
    cal = calibration
    mine = [p for p in points if p["outlier"] and p["label"].split("_")[1] == key]
    if not mine:
        return ["No possible outliers.", ""]
    flagged_in_spectrum = {}
    for p in points:
        if p["outlier"]:
            flagged_in_spectrum.setdefault((p["block"], p["sample"]), set()).add(p["label"].split("_")[1])
    mine.sort(key=lambda p: (p["dataset"], cal.blocks[p["block"]].temperature,
                             cal.blocks[p["block"]].ionic_strength, p["label"], p["sample"]))
    lines = ["| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for p in mine:
        b = cal.blocks[p["block"]]
        others = sorted(flagged_in_spectrum[(p["block"], p["sample"])] - {key})
        dpH = f"{p['dpH']:+.3f}" if np.isfinite(p["dpH"]) else ""
        lines.append(f"| {p['dataset']} | {b.temperature:g} | {b.ionic_strength:g} | {p['sample']} | {p['label']} | "
                     f"{p['pH']:.2f} | {1000 * p['residual']:+.1f} | {abs(p['residual']) / p['typical']:.0f} | {dpH} | "
                     f"{', '.join(others)} |")
    lines.append("")

    # exclusion lines, grouped by dataset and block
    snippet = []
    groups = {}
    for p in mine:
        groups.setdefault((p["dataset"], p["block"]), {}).setdefault(p["label"], []).append(p["sample"])
    for (dataset, i), by_label in groups.items():
        b = cal.blocks[i]
        snippet.append(f"# data/datasets/{dataset}/dataset.toml, block {b.temperature:g} K, {b.ionic_strength:g} M")
        for label, samples in sorted(by_label.items()):
            snippet.append(f'  {{ label = "{label}", samples = {sorted(samples)}, reason = "..." }},')
    lines += ["<details><summary>Lines to exclude these points (only after checking the spectra)</summary>", "",
              "Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.", "",
              "```toml"] + snippet + ["```", "", "</details>", ""]
    return lines


def block_pka(fit, block, key, site):
    """(apparent pKa, uncertainty) of a site in a fit of one block, or None if the
    block does not contain the buffer or the site is the anchor."""
    if ("pKa0", key, site) not in fit.parameters.index:
        return None
    if not any(l.split("_")[1] == key for l in block.shifts):
        return None
    return fit.site_pka(key, site, block.temperature, block.ionic_strength), fit.term(("pKa0", key, site))[1]


def block_gaps(calibration, block_fits):
    """{(key, site): largest |block-alone pKa - joint pKa|} over the blocks that on
    their own determine the site to better than BLOCK_PKA_ERR. The joint fit
    should pass through these points; a large gap means it does not."""
    cal = calibration
    gaps = {}
    for b, f in zip(cal.blocks, block_fits):
        for name in f.parameters.names:
            if name[0] != "pKa0":
                continue
            _, k, site = name
            ve = block_pka(f, b, k, site)
            if ve is None or ve[1] > settings.BLOCK_PKA_ERR:
                continue
            gap = abs(ve[0] - cal.site_pka(k, site, b.temperature, b.ionic_strength))
            gaps[(k, site)] = max(gaps.get((k, site), 0.0), gap)
    return gaps


def summary(solvent, calibration, warnings, plots_by_buffer, ph_plots, block_fits=()):
    """Markdown summary: short text, the figures carry the detail."""
    cal = calibration
    points = cal.points()
    gaps = block_gaps(cal, block_fits) if block_fits else {}
    lines = [f"# Calibration: {solvent}", "",
             f"Anchor: {cal.anchor.buffer} pKa {cal.anchor.site} (source: {cal.anchor.source or 'not given'}).", ""]

    lines += ["## Blocks", "", "| block | shifts | possible outliers | median pH discrepancy |", "|---|---|---|---|"]
    for i, b in enumerate(cal.blocks):
        mine = [p for p in points if p["block"] == i]
        lines.append(f"| {b.name} | {len(mine)} | {sum(p['outlier'] for p in mine)} | "
                     f"{_median_abs([p['dpH'] for p in mine]):.3f} |")
    lines += ["", f"Possible outlier: a residual more than {settings.OUTLIER_SCALE:g} times the typical residual of "
              f"that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above "
              f"{settings.OUTLIER_PH}. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees "
              "with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the "
              "peaks, is the likely problem.", ""]
    lines += [f"![{Path(p).stem}](plots/{Path(p).name})" for p in ph_plots] + [""]

    if warnings:
        lines += ["## Warnings", ""] + [f"- {w}" for w in warnings] + [""]

    lines += ["## pKa parameters", "",
              "| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | block gap | |",
              "|---|---|---|---|---|---|---|---|"]
    for k in buffer_keys(cal):
        for site in range(1, cal.buffers[k].nsites + 1):
            if k == cal.anchor.buffer and site == cal.anchor.site:
                lines.append(f"| {k} | {site} | anchor | | | | | |")
                continue
            note = cal.site_note(k, site)
            gap = f"{gaps[(k, site)]:.3f}" if (k, site) in gaps else ""
            lines.append(f"| {k} | {site} | " + " | ".join(_fmt(cal.term((t, k, site))) for t in ("pKa0", "dH", "dCp", "b"))
                         + f" | {gap} | {note} |")
    lines += ["", f"T0 = {settings.T0} K. Uncertainties use the observed scatter of the residuals. "
              "Block gap: the largest difference (pH units) between the joint fit and a block fitted on its own, "
              f"over the blocks that determine the site to better than {settings.BLOCK_PKA_ERR}.", ""]

    lines += ["## Buffers", ""]
    for k in buffer_keys(cal):
        lines += [f"### {cal.buffers[k].name} ({k})", ""]
        lines += [f"![{Path(p).stem}](plots/{Path(p).name})" for p in plots_by_buffer.get(k, [])] + [""]
        lines += outlier_section(k, cal, points)
    lines += ["Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. "
              "pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.", ""]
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

def _temperature_colours(blocks):
    """One colour per temperature, cool to warm (sequential, no red, which marks outliers)."""
    temps = sorted({b.temperature for b in blocks})
    ramp = plt.get_cmap("viridis")
    return {t: ramp(0.85 * n / max(1, len(temps) - 1)) for n, t in enumerate(temps)}


def plot_buffer(path, key, calibration):
    """Shifts against pH for every resonance of a buffer (columns). One row of
    curves per ionic strength, coloured by temperature, and residuals (ppb) for
    all blocks in the bottom row. Possible outliers are drawn in red."""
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


def _site_terms(fit, key, site):
    """(pKa0, dH, dCp, b) of a fitted site, missing terms as 0."""
    return [(fit.term((t, key, site)) or (0.0, 0.0))[0] for t in ("pKa0", "dH", "dCp", "b")]


def _block_points(calibration, block_fits, value_err):
    """[(block, value, err)] from each block fitted alone; value_err(block_fit) -> (v, e) or None."""
    out = []
    for b, f in zip(calibration.blocks, block_fits):
        ve = value_err(f, b)
        if ve is not None:
            out.append((b, ve[0], ve[1]))
    return out


def plot_pka(path, key, calibration, block_fits):
    """Apparent pKa of each site (rows) against temperature (left, one colour per
    ionic strength) and against ionic strength (right, one colour per
    temperature). Points: each block fitted alone (omitted where the block barely
    determines the site, so that they would only repeat its prior); lines: joint fit."""
    cal = calibration
    buf = cal.buffers[key]
    temps = sorted({b.temperature for b in cal.blocks})
    strengths = sorted({b.ionic_strength for b in cal.blocks})
    T_grid = np.linspace(min(temps) - 3, max(temps) + 3, 100)
    I_grid = np.linspace(0, max(strengths) * 1.05, 100)
    t_colour = _temperature_colours(cal.blocks)
    i_colour = {I: COLOURS[n % 7] for n, I in enumerate(strengths)}
    fig, axes = plt.subplots(buf.nsites, 2, figsize=(7.6, 3.0 * buf.nsites), squeeze=False)
    for row, site in enumerate(range(1, buf.nsites + 1)):
        anchored = key == cal.anchor.buffer and site == cal.anchor.site
        left, right = axes[row]
        if anchored:
            curve = lambda T, I: cal.anchor.pka(T, I)[0]
        else:
            pka0, dH, dCp, b = _site_terms(cal, key, site)
            z = buf.site_charge(site)
            curve = lambda T, I: apparent_pka(pka0, dH, dCp, b, z, T, I, settings.T0)

        def alone(f, blk):
            ve = None if anchored else block_pka(f, blk, key, site)
            if ve is None or ve[1] > settings.RESTRAINT_RATIO * buf.prior("pKa0", site)[1]:
                return None
            return ve
        pts = _block_points(cal, block_fits, alone)

        for I in strengths:
            left.plot(T_grid, [curve(T, I) for T in T_grid], "-", lw=1.2, color=i_colour[I], label=f"{I:g} M")
        for blk, v, e in pts:
            left.errorbar(blk.temperature, v, yerr=e, fmt="o", ms=3.5, lw=0.8, color=i_colour[blk.ionic_strength])
        for T in temps:
            right.plot(I_grid, [curve(T, I) for I in I_grid], "-", lw=1.2, color=t_colour[T], label=f"{T:g} K")
        for blk, v, e in pts:
            right.errorbar(blk.ionic_strength, v, yerr=e, fmt="o", ms=3.5, lw=0.8, color=t_colour[blk.temperature])

        note = "anchor table" if anchored else cal.site_note(key, site)
        note = f" ({note})" if note else ""
        left.set_title(f"site {site}{note}: against T", fontsize=9)
        right.set_title(f"site {site}: against I", fontsize=9)
        left.set_xlabel("T (K)", fontsize=8)
        right.set_xlabel("ionic strength (M)", fontsize=8)
        left.set_ylabel("apparent pKa", fontsize=8)
        for ax in (left, right):
            _style(ax)
    axes[0, 0].legend(fontsize=7, frameon=False)
    axes[0, 1].legend(fontsize=7, frameon=False, loc="best")
    fig.suptitle(f"{buf.name}: pKa. Points, each block alone; lines, joint fit", fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_shifts(path, key, calibration, block_fits):
    """Limiting shifts against ionic strength: one row per resonance, one column
    per ionisation state, coloured by temperature. Shown as the change from the
    joint fit's value at T0 and I = 0 (ppb). Points: each block fitted alone
    (omitted where that block barely reaches the state); lines: joint fit."""
    cal = calibration
    buf = cal.buffers[key]
    labels = sorted({o.label for o in cal.observations if o.label.split("_")[1] == key})
    temps = sorted({b.temperature for b in cal.blocks})
    strengths = sorted({b.ionic_strength for b in cal.blocks})
    I_grid = np.linspace(0, max(strengths) * 1.05, 50)
    t_colour = _temperature_colours(cal.blocks)
    states = buf.nsites + 1
    fig, axes = plt.subplots(len(labels), states, figsize=(2.7 * states + 0.6, 2.3 * len(labels) + 0.6),
                             squeeze=False, sharex=True)
    for r, label in enumerate(labels):
        for j in range(states):
            ax = axes[r, j]
            d0 = cal.term(("delta0", label, j))[0]
            aT = (cal.term(("aT", label, j)) or (0.0, 0.0))[0]
            aI = (cal.term(("aI", label, j)) or (0.0, 0.0))[0]
            for T in temps:
                ax.plot(I_grid, 1000 * (aT * (T - settings.T0) + aI * I_grid), "-", lw=1.2, color=t_colour[T])
            errs = []
            for blk, f in zip(cal.blocks, block_fits):
                term = f.term(("delta0", label, j)) if label in blk.shifts else None
                if term is not None:
                    errs.append((blk, 1000 * (term[0] - d0), 1000 * term[1]))
            if errs:
                typical = np.median([e for _, _, e in errs])
                for blk, v, e in errs:
                    if e <= max(5 * typical, 2.0):
                        ax.errorbar(blk.ionic_strength, v, yerr=e, fmt="o", ms=3, lw=0.8, color=t_colour[blk.temperature])
            ax.axhline(0, color="#ccc", lw=0.6)
            if r == 0:
                ax.set_title(f"state {j}", fontsize=9)
            if j == 0:
                ax.set_ylabel(f"{label}\nΔδ (ppb)", fontsize=8)
            if r == len(labels) - 1:
                ax.set_xlabel("ionic strength (M)", fontsize=8)
            _style(ax)
    for T, colour in t_colour.items():
        axes[0, 0].plot([], [], "-", color=colour, label=f"{T:g} K")
    axes[0, 0].legend(fontsize=7, frameon=False)
    fig.suptitle(f"{buf.name}: limiting shifts, change from T0 and I = 0. State 0 is the most protonated.", fontsize=10)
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
                entry["poorly_determined"] = cal.site_note(k, site) != ""
                if entry["poorly_determined"]:
                    entry["note"] = cal.site_note(k, site)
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
  main table {{ border-collapse: collapse; font-size: 0.9rem; margin: 0.5rem 0 1rem; display: block; overflow-x: auto; }}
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
    """The report landing page: one link per solvent (solvents maps each solvent to
    its dataset names), with the datasets fitted alone and their comparison."""
    lines = ["# Calibration report", "",
             "Fitted in the repository from the raw data in `data/datasets/`. One page per solvent, with every "
             "dataset of that solvent combined: the calibration the app uses. Where a solvent has several "
             "datasets, each is also fitted on its own and the fits are compared.", ""]
    for solvent, names in solvents.items():
        lines.append(f"- [{solvent}]({solvent}/index.html)")
        if len(names) > 1:
            lines += [f"    - [{n}]({solvent}/{n}/index.html) alone" for n in names]
            lines.append(f"    - [comparison of the datasets]({solvent}/comparison/index.html)")
    lines += ["", f'<p class="build">{build_info}</p>']
    report_page(path, "\n".join(lines), "Calibration report", root="../")


# ---------------------------------------------------------------------------
# Comparison of datasets fitted alone
# ---------------------------------------------------------------------------

COMPARE_SHIFT_ERR = {"1H": 0.002, "19F": 0.02, "31P": 0.01}   # ppm: limiting shifts compared only below these
COMPARE_EDGE = 1.5   # pH units: a site this close to either end of the common pH range is marked
# ...and for their coefficients, these multiples of it (aT per K, aI per M)
COMPARE_TERM_FACTOR = {"delta0": 1.0, "aT": 0.1, "aI": 1.0}


def _ph_range(calibration):
    """Lowest and highest fitted pH of the samples the indicators determine."""
    pHs = [calibration.x[j] for j, n in enumerate(calibration.parameters.names)
           if n[0] == "pH" and calibration.term(n)[1] < settings.UNDETERMINED_PH_ERR]
    return min(pHs), max(pHs)


def _conditions(calibration):
    return {(round(b.temperature, 1), round(b.ionic_strength, 3)) for b in calibration.blocks}


def _sites(calibration):
    """(key, site) of every fitted, non-anchor site."""
    return sorted({(n[1], n[2]) for n in calibration.parameters.names if n[0] == "pKa0"})


def compare_fits(fits):
    """Differences between datasets fitted alone, at the conditions every dataset
    measured. fits maps dataset name to Fit; the first (in name order) is the
    reference. Returns (reference, common conditions, pKa rows, shift rows)."""
    names = sorted(fits)
    ref = names[0]
    common = sorted(set.intersection(*(_conditions(f) for f in fits.values())))
    pka_rows, shift_rows = [], []
    for other in names[1:]:
        a, b = fits[ref], fits[other]
        (lo_a, hi_a), (lo_b, hi_b) = _ph_range(a), _ph_range(b)
        lo, hi = max(lo_a, lo_b), min(hi_a, hi_b)
        for key, site in sorted(set(_sites(a)) & set(_sites(b))):
            z = a.buffers[key].site_charge(site)
            pka = a.term(("pKa0", key, site))[0]
            edge = pka - lo < COMPARE_EDGE or hi - pka < COMPARE_EDGE
            for T, I in common:
                pka_rows.append(dict(dataset=other, key=key, site=site, z=z, T=T, I=I, edge=edge,
                                     d=b.site_pka(key, site, T, I) - a.site_pka(key, site, T, I)))
        labels = {o.label: next(bl.nucleus[o.label] for bl in a.blocks if o.label in bl.nucleus) for o in a.observations}
        for name in a.parameters.names:
            if name[0] != "delta0" or name not in b.parameters.index:
                continue
            _, label, state = name
            nucleus = labels[label]
            if a.term(name)[1] > COMPARE_SHIFT_ERR[nucleus] or b.term(name)[1] > COMPARE_SHIFT_ERR[nucleus]:
                continue
            for T, I in common:
                shift = lambda f: limiting_shift(f.term(name)[0], (f.term(("aT", label, state)) or (0.0, 0.0))[0],
                                                 (f.term(("aI", label, state)) or (0.0, 0.0))[0], T, I, settings.T0)
                shift_rows.append(dict(dataset=other, label=label, state=state, nucleus=nucleus, T=T, I=I,
                                       d=1000 * float(shift(b) - shift(a))))
    return ref, common, pka_rows, shift_rows


def _parity(ax, points, title, unit):
    """One parity panel: points are (x, xerr, y, yerr, label, hollow)."""
    if not points:
        ax.set_visible(False)
        return
    x, xe, y, ye, labels, hollow = zip(*points)
    lo, hi = min(min(x), min(y)), max(max(x), max(y))
    pad = 0.05 * (hi - lo or 1.0)
    ax.plot([lo - pad, hi + pad], [lo - pad, hi + pad], color="#999", lw=0.8)
    for xi, xei, yi, yei, label, h in points:
        ax.errorbar(xi, yi, xerr=xei, yerr=yei, fmt="o", ms=3.5, lw=0.8, color=COLOURS[0],
                    mfc="white" if h else COLOURS[0])
        if label:
            ax.annotate(label, (xi, yi), xytext=(3, 2), textcoords="offset points", fontsize=5.5, color="#555")
    ax.set_title(f"{title} ({unit})" if unit else title, fontsize=9)
    _style(ax)


def plot_parity(path, fits, edge):
    """Each fitted parameter of one dataset against the same parameter of the
    reference dataset (the first in name order): pKa terms by site, limiting
    shifts and their coefficients by nucleus. edge: sites to draw hollow."""
    names = sorted(fits)
    ref, other = fits[names[0]], fits[names[1]]

    def pair(name):
        a, b = ref.term(name), other.term(name)
        return None if a is None or b is None else (a[0], a[1], b[0], b[1])

    sites = sorted(set(_sites(ref)) & set(_sites(other)))
    site_panels = [("pKa0", "pKa0 (T0, I = 0)", ""), ("dH", "dH", "kJ/mol"), ("dCp", "dCp", "kJ/mol/K"), ("b", "b", "1/M")]
    nuclei = {}
    for o in ref.observations:
        nuclei[o.label] = next(bl.nucleus[o.label] for bl in ref.blocks if o.label in bl.nucleus)
    shift_names = [n for n in ref.parameters.names if n[0] in ("delta0", "aT", "aI") and n in other.parameters.index]
    present = sorted({nuclei[n[1]] for n in shift_names})
    panels = [(t, title, unit, "site") for t, title, unit in site_panels]
    panels += [("delta0", f"{nuc} limiting shift", "ppm", nuc) for nuc in present]
    panels += [("aT", "limiting shift, aT", "ppb/K", None), ("aI", "limiting shift, aI", "ppb/M", None)]

    ncol = 4
    nrow = -(-len(panels) // ncol)
    fig, axes = plt.subplots(nrow, ncol, figsize=(3.0 * ncol, 2.9 * nrow), squeeze=False)
    for ax, (term, title, unit, group) in zip(axes.flat, panels):
        points = []
        if group == "site":
            for key, site in sites:
                v = pair((term, key, site))
                if v is not None:
                    points.append((*v, f"{key} {site}", (key, site) in edge))
        else:
            scale = 1.0 if term == "delta0" else 1000.0
            for n in shift_names:
                if n[0] != term or (group and nuclei[n[1]] != group):
                    continue
                v = pair(n)
                limit = COMPARE_SHIFT_ERR[nuclei[n[1]]] * COMPARE_TERM_FACTOR[term]
                if v is None or v[1] > limit or v[3] > limit:
                    continue
                points.append((v[0] * scale, v[1] * scale, v[2] * scale, v[3] * scale, "", False))
        _parity(ax, points, title, unit)
    for ax in axes.flat[len(panels):]:
        ax.set_visible(False)
    for ax in axes[:, 0]:
        ax.set_ylabel(names[1], fontsize=7)
    for ax in axes[-1, :]:
        ax.set_xlabel(names[0], fontsize=7)
    fig.suptitle(f"{names[1]} against {names[0]}, each fitted alone", fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def _cells(value_err, digits, scale=1.0):
    """Value and uncertainty as two table cells, or two empty cells."""
    if value_err is None:
        return ["", ""]
    v, e = value_err
    return [f"{scale * v:.{digits}f}", f"{scale * e:.{digits}f}"]


def _pka_table(fits, names):
    """Header and rows: every site, pKa0, dH, dCp and b of each dataset with uncertainties."""
    terms = [("pKa0", "pKa0", 4), ("dH", "dH (kJ/mol)", 2), ("dCp", "dCp (kJ/mol/K)", 3), ("b", "b (1/M)", 3)]
    header = ["buffer", "site", "z"]
    for _, title, _ in terms:
        for n in names:
            header += [f"{title}, {n}", f"u, {n}"]
    rows = []
    for key, site in sorted(set.union(*(set(_sites(f)) for f in fits.values())), key=lambda ks: (ks[0].lower(), ks[1])):
        z = next(iter(fits.values())).buffers[key].site_charge(site)
        row = [key, str(site), f"{z:+d}"]
        for term, _, digits in terms:
            for n in names:
                row += _cells(fits[n].term((term, key, site)), digits)
        rows.append(row)
    return header, rows


def _shift_table(fits, names):
    """Header and rows: every limiting shift, delta0 (ppm), aT (ppb/K) and aI (ppb/M) of each dataset."""
    terms = [("delta0", "delta0 (ppm)", 4, 1.0), ("aT", "aT (ppb/K)", 3, 1000.0), ("aI", "aI (ppb/M)", 1, 1000.0)]
    header = ["resonance", "nucleus", "state"]
    for _, title, _, _ in terms:
        for n in names:
            header += [f"{title}, {n}", f"u, {n}"]
    nucleus = {l: b.nucleus[l] for f in fits.values() for b in f.blocks for l in b.nucleus}
    states = sorted({(n[1], n[2]) for f in fits.values() for n in f.parameters.names if n[0] == "delta0"},
                    key=lambda ls: (ls[0].split("_")[1].lower(), ls[0], ls[1]))
    rows = []
    for label, state in states:
        row = [label, nucleus[label], str(state)]
        for term, _, digits, scale in terms:
            for n in names:
                row += _cells(fits[n].term((term, label, state)), digits, scale)
        rows.append(row)
    return header, rows


def _markdown_table(header, rows):
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + ["| " + " | ".join(r) + " |" for r in rows]


def _csv(path, header, rows):
    import csv
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def comparison(folder, solvent, fits, root="../../../"):
    """A page comparing the datasets of one solvent, each fitted alone."""
    folder = Path(folder)
    (folder / "plots").mkdir(parents=True, exist_ok=True)
    ref, common, pka_rows, shift_rows = compare_fits(fits)
    others = sorted(fits)[1:]
    lines = [f"# {solvent}: datasets fitted alone", "",
             "Each dataset is fitted on its own with exactly the same code and settings as the combined "
             "calibration: " + ", ".join(f"[{n}](../{n}/index.html)" for n in sorted(fits)) + ". "
             f"Differences are each dataset minus {ref}, evaluated at the conditions every dataset measured: "
             + ", ".join(f"{T:g} K and {I:g} M" for T, I in common) + ".", ""]
    edge = {(r["key"], r["site"]) for r in pka_rows if r["edge"]}
    for other in others:
        png = f"parity-{other}.png"
        plot_parity(folder / "plots" / png, {ref: fits[ref], other: fits[other]}, edge)
        lines += [f"![parameters, {other} against {ref}](plots/{png})", ""]
    lines += ["Each point is one fitted parameter, from each dataset fitted alone, with its uncertainty; the line "
              f"is equality. Hollow points: sites within {COMPARE_EDGE:g} pH units of either end of the pH range "
              "both fits cover, where few samples define them. Limiting shifts and their coefficients are shown "
              "only where both fits determine them well.", ""]

    names = sorted(fits)
    pka_header, pka_table = _pka_table(fits, names)
    shift_header, shift_table = _shift_table(fits, names)
    _csv(folder / "pKa-parameters.csv", pka_header, pka_table)
    _csv(folder / "limiting-shifts.csv", shift_header, shift_table)
    lines += ["## pKa parameters", "",
              "Each dataset fitted alone. Download as [CSV](pKa-parameters.csv). z: charge of the protonated form; "
              "u: standard uncertainty.", ""]
    lines += _markdown_table(pka_header, pka_table) + [""]
    lines += ["## Limiting shifts", "",
              "Each dataset fitted alone: limiting shift at T0 and I = 0 (delta0), and its temperature (aT) and "
              "ionic-strength (aI) coefficients. State 0 is the most protonated. Download as "
              "[CSV](limiting-shifts.csv). A state the data barely reach has a large uncertainty.", ""]
    lines += _markdown_table(shift_header, shift_table) + [""]

    if pka_rows:
        lines += ["## Apparent pKa differences at the common conditions", "",
                  "| dataset | buffer | site | z | mean | sd | min | max | |", "|---|---|---|---|---|---|---|---|---|"]
        for other in others:
            for key, site in sorted({(r["key"], r["site"]) for r in pka_rows if r["dataset"] == other},
                                    key=lambda ks: (ks[0].lower(), ks[1])):
                d = np.array([r["d"] for r in pka_rows if r["dataset"] == other and (r["key"], r["site"]) == (key, site)])
                r0 = next(r for r in pka_rows if (r["key"], r["site"]) == (key, site))
                note = "near end of pH range" if r0["edge"] else ""
                lines.append(f"| {other} | {key} | {site} | {r0['z']:+d} | {d.mean():+.3f} | {d.std():.3f} | "
                             f"{d.min():+.3f} | {d.max():+.3f} | {note} |")
        lines.append("")

    if shift_rows:
        lines += ["## Limiting-shift differences by nucleus", "",
                  "Median difference (ppb) over the well-determined limiting shifts of each nucleus, at each "
                  "common condition. A difference that is the same everywhere suggests referencing.", "",
                  "| dataset | nucleus | " + " | ".join(f"{T:g} K, {I:g} M" for T, I in common) + " |",
                  "|---|---|" + "---|" * len(common)]
        for other in others:
            for nucleus in sorted({r["nucleus"] for r in shift_rows}):
                cells = []
                for T, I in common:
                    d = [r["d"] for r in shift_rows if r["dataset"] == other and r["nucleus"] == nucleus
                         and (r["T"], r["I"]) == (T, I)]
                    cells.append(f"{np.median(d):+.1f}" if d else "")
                lines.append(f"| {other} | {nucleus} | " + " | ".join(cells) + " |")
        lines.append("")

    text = "\n".join(lines)
    (folder / "summary.md").write_text(text)
    report_page(folder / "index.html", text, f"{solvent}: datasets compared", root=root)
