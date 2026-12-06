"""Quality control of single blocks: find what to check, one change at a time.

One badly picked peak can distort a block's pH scale, or the pKa it shares with
other peaks of the same buffer, so that good peaks then look wrong too. Ranking
peaks by how badly they fit therefore can point at the wrong ones. Instead, each
suspect peak is removed in turn and the block refitted, and we ask how much the
*other* peaks improve: the mean pH discrepancy of all other peaks, compared
between the full fit and the fit without the suspect. The peak whose removal
improves the others most is the one to check first. Individual outlying points
are only listed once no peak stands out.
"""
from dataclasses import dataclass, replace

import numpy as np

from . import settings
from .fit import fit


def median_abs(values):
    values = [abs(v) for v in values if np.isfinite(v)]
    return float(np.median(values)) if values else float("nan")


def mean_abs(values):
    values = [abs(v) for v in values if np.isfinite(v)]
    return float(np.mean(values)) if values else float("nan")


def others(points, label):
    """Mean |pH discrepancy| of every peak except label."""
    return mean_abs([p["dpH"] for p in points if p["label"] != label])


@dataclass
class BlockDiagnosis:
    block: object
    agreement: float          # median |pH discrepancy| of the block fit
    suspects: list            # (label, median |dpH|, outlying points, points)
    trials: list              # (label, others before, others after), most improved first
    recommended: object       # label to check first, or None
    transition: list          # samples where the recommended peak is in its transition
    samples: list             # (sample, labels) where several peaks are outlying
    points: list              # remaining individual outlying points


def diagnose(block, block_fit, buffers, anchor):
    points = block_fit.points()
    agreement = median_abs([p["dpH"] for p in points])

    suspects = []
    for label in sorted({p["label"] for p in points}):
        pts = [p for p in points if p["label"] == label]
        n_out = sum(p["outlier"] for p in pts)
        med = median_abs([p["dpH"] for p in pts])
        if med > settings.BAD_RESONANCE_PH or n_out / len(pts) > settings.BAD_RESONANCE_FRACTION:
            suspects.append((label, med, n_out, len(pts)))
    suspects.sort(key=lambda s: -s[1])

    # remove each suspect in turn and refit, starting from the current fit
    trials = []
    start_pH = {(block.name, block.samples[s]): block_fit.pH(0, s)[0]
                for s in range(len(block.samples)) if block_fit.pH(0, s)}
    start = {name: v for name, v in zip(block_fit.parameters.names, block_fit.x) if name[0] != "pH"}
    # Every peak is tried, so the plot shows whether one stands out from the rest.
    # Only needed when something looks wrong; the refits start from the current
    # fit and use a looser tolerance, as only the size of the improvement matters.
    trial_fits = {}
    for label in sorted({p["label"] for p in points}) if suspects else []:
        trial = replace(block, exclude=block.exclude + [{"label": label}])
        trial_fits[label] = fit([trial], buffers, anchor, start_pH=start_pH, start=start, tolerance=1e-6)
        trials.append((label, others(points, label), others(trial_fits[label].points(), label)))
    trials.sort(key=lambda t: t[2] / t[1])

    recommended, transition = None, []
    if trials and trials[0][2] < (1 - settings.IMPROVEMENT) * trials[0][1]:
        recommended = trials[0][0]
        # Samples within one pH unit of one of the buffer's pKa values, on the pH
        # scale of the fit without this peak: excluding only these keeps the
        # plateaus, which still pin the peak's limiting shifts.
        f = trial_fits[recommended]
        key = recommended.split("_")[1]
        pkas = [f.site_pka(key, site, block.temperature, block.ionic_strength)
                for site in range(1, buffers[key].nsites + 1)]
        for s, sample in enumerate(block.samples):
            ph = f.pH(0, s)
            if ph is not None and min(abs(ph[0] - k) for k in pkas) <= 1.0:
                transition.append(sample)

    samples, singles = [], []
    if recommended is None:
        outlying = [p for p in points if p["outlier"]]
        per_sample = {}
        for p in outlying:
            per_sample.setdefault(p["sample"], []).append(p)
        # several peaks of *different* buffers outlying in one sample points to the sample
        samples = [(s, sorted({p["label"] for p in ps})) for s, ps in sorted(per_sample.items())
                   if len({p["label"].split("_")[1] for p in ps}) >= 3]
        singles = [p for p in outlying if p["sample"] not in {s for s, _ in samples}]
    return BlockDiagnosis(block, agreement, suspects, trials, recommended, transition, samples, singles)
