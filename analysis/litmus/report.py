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

def _median_abs(values):
    values = [abs(v) for v in values if np.isfinite(v)]
    return float(np.median(values)) if values else float("nan")


def summary(solvent, calibration, block_fits, diagnoses, warnings, plots):
    """Markdown summary of one solvent's calibration, its quality and its block fits."""
    cal = calibration
    points = cal.points()
    lines = [f"# Calibration: {solvent}", "",
             f"Anchor: {cal.anchor.buffer} pKa {cal.anchor.site} (source: {cal.anchor.source or 'not given'}).", "",
             "Quality is judged by the **pH discrepancy** of each shift: its residual divided by the "
             "local slope d(delta)/d(pH), i.e. how far in pH units the peak disagrees with the sample's "
             "fitted pH (only where the peak is pH-sensitive). No absolute shift uncertainty is assumed: "
             f"parameter uncertainties use the observed scatter of the residuals ({cal.scale:.2f} x the nominal values in settings).", ""]

    actions = [d for d in diagnoses if d.recommended or d.suspects or d.samples or d.points]
    if actions:
        lines += ["## Suggested actions", "",
                  "From each block's own fit. Check each item in the spectra (stack.pdf, peaks/) before "
                  "excluding anything, and make one change at a time: a single bad peak distorts the whole "
                  "block, so other problems may disappear once it is dealt with.", ""]
    for d in actions:
        b = d.block
        lines += [f"### {b.name}", "", f"Median pH discrepancy: {d.agreement:.3f}.", ""]
        if d.trials:
            lines += ["Each suspect peak was removed in turn and the block refitted. The plot shows the mean pH "
                      "discrepancy of all the *other* peaks, with the suspect included (grey) and removed "
                      "(colour): a bad peak drags the others, so removing it makes them agree better.", "",
                      f"![checks]({check_plot_name(b)})", ""]
        excludes = []
        if d.recommended:
            _, before, after = next(t for t in d.trials if t[0] == d.recommended)
            lines += [f"Removing **{d.recommended}** brings the other peaks into better agreement (mean pH "
                      f"discrepancy {before:.3f} → {after:.3f}). Check this peak in the spectra first, then re-run.", ""]
            if d.transition:
                lines += [f"If the problem is confined to its transition, exclude only samples "
                          f"{_ranges(d.transition)} (within one pH unit of a pKa), keeping the plateaus that "
                          "pin its limiting shifts. Otherwise exclude the whole peak.", ""]
                excludes.append(f'  {{ label = "{d.recommended}", samples = {d.transition}, reason = "..." }},')
                excludes.append(f'  # or the whole peak: {{ label = "{d.recommended}", reason = "..." }},')
            else:
                excludes.append(f'  {{ label = "{d.recommended}", reason = "..." }},')
        else:
            if d.suspects:
                lines.append("These peaks fit poorly, but removing any one of them does not bring the rest "
                             "into agreement: " + ", ".join(label for label, *_ in d.suspects) + ".")
                lines.append("")
            for sample, labels in d.samples:
                lines.append(f"- **sample {sample}**: peaks of several buffers outlying ({', '.join(labels)}).")
                excludes.append(f'  {{ sample = {sample}, reason = "..." }},')
            if d.samples:
                lines.append("")
            shown = sorted(d.points, key=lambda p: -abs(p["residual"]) / p["typical"])[:12]
            if len(d.points) > len(shown):
                lines.append(f"The {len(shown)} largest of {len(d.points)} outlying points (all are in points.csv):")
                lines.append("")
            for p in shown:
                dpH = f", pH discrepancy {p['dpH']:+.3f}" if np.isfinite(p["dpH"]) else ""
                lines.append(f"- {p['label']} in sample {p['sample']}: residual {p['residual']:+.4f} ppm "
                             f"({abs(p['residual']) / p['typical']:.0f} x typical for {p['nucleus']}{dpH}).")
            by_label = {}
            for p in shown:
                by_label.setdefault(p["label"], []).append(p["sample"])
            for label, samples in sorted(by_label.items()):
                excludes.append(f'  {{ label = "{label}", samples = {sorted(samples)}, reason = "..." }},')
            lines.append("")
        if excludes:
            lines += [f"To exclude, add to the `[[block]]` at {b.temperature:g} K, {b.ionic_strength:g} M in "
                      f"`data/datasets/{b.dataset}/dataset.toml`, giving the reason you found:", "",
                      "```toml", "exclude = ["] + excludes + ["]", "```", ""]

    if warnings:
        lines += ["## Warnings", ""] + [f"- {w}" for w in warnings] + [""]

    lines += ["## Blocks", "",
              "| block | anchored | shifts | outliers | median pH discrepancy | largest shift of a sample pH by the joint fit |",
              "|---|---|---|---|---|---|"]
    for i, b in enumerate(cal.blocks):
        mine = [p for p in points if p["block"] == i]
        diffs = [abs(block_fits[i].pH(0, s)[0] - cal.pH(i, s)[0]) for s in range(len(b.samples))
                 if cal.pH(i, s) is not None and block_fits[i].pH(0, s) is not None
                 and cal.pH(i, s)[1] < settings.UNDETERMINED_PH_ERR]
        anchored = "yes" if i in cal.anchor_values else "no"
        lines.append(f"| {b.name} | {anchored} | {len(mine)} | {sum(p['outlier'] for p in mine)} | "
                     f"{_median_abs([p['dpH'] for p in mine]):.3f} | {max(diffs, default=float('nan')):.3f} |")
    lines += ["",
              f"*Outliers*: shifts whose pH discrepancy exceeds {settings.OUTLIER_PH} pH units (where the peak is "
              f"pH-sensitive), or whose residual exceeds {settings.OUTLIER_SCALE:g} times the typical residual of "
              "that nucleus (which catches points on plateaus).",
              "*Largest shift of a sample pH by the joint fit*: each block is also fitted on its own; this is the "
              "largest difference, over the block's samples, between the pH from that fit and the pH from the "
              "fit of all blocks together. A large value means the block disagrees with the others.", ""]

    lines += ["## Resonances", "",
              "| resonance | shifts | typical residual (ppm) | median pH discrepancy | outliers |",
              "|---|---|---|---|---|"]
    for label in sorted({p["label"] for p in points}, key=str.lower):
        pts = [p for p in points if p["label"] == label]
        typical = 1.4826 * float(np.median([abs(p["residual"]) for p in pts]))
        lines.append(f"| {label} | {len(pts)} | {typical:.4f} | {_median_abs([p['dpH'] for p in pts]):.3f} | "
                     f"{sum(p['outlier'] for p in pts)} |")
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
    lines += ["", f"T0 = {settings.T0} K.", ""]

    if plots:
        lines += ["## Plots", "",
                  "Points: observed shifts at the calibration pH. Solid lines: calibration. "
                  "Dashed lines: each block's own fit. Lower panels: residuals.", ""]
        lines += [f"![{Path(p).stem}](plots/{Path(p).name})" for p in plots]
        lines.append("")
    return "\n".join(lines)


def points_file(path, calibration):
    """Every shift with its residual, pH discrepancy and outlier flag, as CSV."""
    cal = calibration
    rows = ["block,sample,label,nucleus,pH,residual_ppm,pH_discrepancy,outlier"]
    for p in cal.points():
        rows.append(f"{cal.blocks[p['block']].name},{p['sample']},{p['label']},{p['nucleus']},"
                    f"{p['pH']:.4f},{p['residual']:.5f},{p['dpH']:.4f},{p['outlier']}")
    Path(path).write_text("\n".join(rows) + "\n")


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


def check_plot_name(block):
    return f"plots/checks-{block.dataset}-{block.temperature:g}K-{block.ionic_strength:g}M.png"


# ---------------------------------------------------------------------------
# Plots
# ---------------------------------------------------------------------------

def plot_checks(path, diagnosis):
    """For each suspect peak: mean pH discrepancy of the other peaks with the
    suspect included (grey) and removed (colour)."""
    d = diagnosis
    if not d.trials:
        return
    trials = d.trials[::-1]
    y = np.arange(len(trials))
    fig, ax = plt.subplots(figsize=(7, 0.45 * len(trials) + 1.2))
    ax.barh(y + 0.18, [t[1] for t in trials], height=0.34, color="#bbbbbb", label="suspect included")
    ax.barh(y - 0.18, [t[2] for t in trials], height=0.34,
            color=[COLOURS[1] if t[0] == d.recommended else COLOURS[0] for t in trials], label="suspect removed")
    ax.set_yticks(y, [t[0] for t in trials])
    ax.set_xlabel("mean pH discrepancy of the other peaks", fontsize=8)
    ax.set_title(f"{d.block.name}: effect of removing each suspect peak", fontsize=9, loc="left")
    ax.legend(fontsize=7, frameon=False, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    _style(ax)
    ax.tick_params(axis="y", labelsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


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
