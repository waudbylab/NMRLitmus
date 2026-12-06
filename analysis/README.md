# Analysis

```
pip install -r analysis/requirements.txt
python analysis/run.py            # writes build/<solvent>/
```

| file | contents |
|---|---|
| `litmus/model.py` | the physical model: populations, observed shifts, pKa(T, I), limiting shifts(T, I) |
| `litmus/data.py` | domain types and readers for `data/` |
| `litmus/fit.py` | the least-squares fit |
| `litmus/qc.py` | per-block checks: which peak or sample to look at first |
| `litmus/report.py` | summary, plots, calibration file |
| `litmus/settings.py` | fixed settings: T0, shift noise per nucleus, restraint widths |
| `run.py` | builds everything |

## What is fitted

For each solvent, all blocks from all datasets are fitted together. The
parameters are one pH per sample per block; for each buffer site, pKa0 (at T0 and
I = 0) plus dH, dCp and b where the data span enough conditions; and for each
resonance and ionisation state, delta0 plus aT and aI likewise:

    pKa'(T, I) = pKa0 + dH h(T) + dCp c(T) - A(T) [(z-1)^2 - z^2] D(I) + b I
    delta(T, I) = delta0 + aT (T - T0) + aI I
    delta_obs   = sum over states of population x delta

The anchor site takes its value from the anchor table in every block that
contains it, so it sets the pH scale. Blocks without the anchor are placed on the
scale through the indicators they share with other blocks.

Each block is also fitted on its own. The plots overlay both fits (solid:
calibration, dashed: block), so a block that disagrees with the rest shows up.
Near the ends of a block's pH range, where only one or two indicators are
sensitive, the block alone may not fix the pH well; the consistency plot shows
this as large error bars rather than as a disagreement.

## Judging the fit without knowing the shift uncertainty

Absolute shift uncertainties are hard to know, so nothing depends on them:

* **pH discrepancy** of a shift: its residual divided by the local slope
  d(delta)/d(pH), i.e. how far in pH units the peak disagrees with the sample's
  fitted pH. Only used where the peak is pH-sensitive.
* **Typical residual** of each nucleus: a robust spread (1.4826 x median |r|),
  used to catch outliers on plateaus. Parameter uncertainties use this observed
  scatter, not the nominal noise in settings, which only sets the relative
  weights of the nuclei.
* **Weight cap.** A peak's pH information grows with its total shift change, so
  a 19F peak moving 10 ppm would dominate the pH scale. Peaks spanning more than
  `WEIGHT_CAP_PPM` (1 ppm) have their noise scaled up in proportion.
* **One change at a time.** A bad peak drags the pH scale and the pKa it shares
  with other peaks of its buffer, so the worst-fitting peaks are not always the
  culprits. When a block has outliers, each peak is removed in turn and the block refitted; the one
  whose removal most improves the *other* peaks (their mean pH discrepancy) is
  suggested first, with a ready-made `exclude` entry, either for the whole peak
  or only for the samples in its transition.

## Outputs (`build/<solvent>/`)

* `summary.md`: suggested actions, warnings, pH discrepancies per block and per
  resonance, pKa parameters, and all plots.
* `points.csv`: every shift with its residual, pH discrepancy and outlier flag.
* `calibration-<solvent>.json`: the calibration, with validity ranges.
* `plots/<buffer>.png`: shifts against pH, one row per ionic strength, coloured
  by temperature, with both fits and residuals (ppb).
* `plots/pKa-<buffer>.png` (several blocks): apparent pKa of each site against
  temperature, block-alone values as points, joint fit as lines.
* `plots/consistency.png` (several blocks): pH from each block alone minus the
  joint-fit pH.
* `plots/pH-<dataset>.png`: NMR pH against electrode (or nominal) pH.
* `plots/check-<block>.png`, `plots/removal-<block>.png`: the per-block checks.
