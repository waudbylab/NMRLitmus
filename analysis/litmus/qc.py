"""Quality control of single blocks: find what to check, one change at a time.

One badly picked peak can distort a block's whole pH scale, so that many good
peaks then look wrong too. Ranking peaks by how badly they fit therefore points
at the wrong ones. Instead, each suspect peak is removed in turn and the block is
refitted: the peak whose removal brings the rest into agreement is the one to
check first. Individual outlying points are only listed once no peak stands out.
"""
from dataclasses import dataclass, replace

import numpy as np

from . import settings
from .fit import fit


def median_abs(values):
    values = [abs(v) for v in values if np.isfinite(v)]
    return float(np.median(values)) if values else float("nan")


@dataclass
class BlockDiagnosis:
    block: object
    agreement: float          # median |pH discrepancy| of the block fit
    suspects: list            # (label, median |dpH|, outlying points, points)
    trials: list              # (label, agreement after removing it), best first
    recommended: object       # label to check first, or None
    samples: list             # (sample, labels) where several peaks are outlying
    points: list              # remaining individual outlying points


def diagnose(block, block_fit, buffers, anchor, max_trials=8):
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
    for label, *_ in suspects[:max_trials]:
        trial = replace(block, exclude=block.exclude + [{"label": label}])
        f = fit([trial], buffers, anchor, start_pH=start_pH, start=start)
        trials.append((label, median_abs([p["dpH"] for p in f.points()])))
    trials.sort(key=lambda t: t[1])

    recommended = None
    if trials and trials[0][1] < (1 - settings.IMPROVEMENT) * agreement:
        recommended = trials[0][0]

    samples, singles = [], []
    if recommended is None:
        outlying = [p for p in points if p["outlier"]]
        per_sample = {}
        for p in outlying:
            per_sample.setdefault(p["sample"], []).append(p)
        samples = [(s, sorted({p["label"] for p in ps})) for s, ps in sorted(per_sample.items()) if len(ps) >= 3]
        singles = [p for p in outlying if p["sample"] not in {s for s, _ in samples}]
    return BlockDiagnosis(block, agreement, suspects, trials, recommended, samples, singles)
