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
| `litmus/report.py` | summary, plots, database.json for the app, HTML report |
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

A site gets dH, dCp and b only if at least one block on its own determines its
pKa to better than `MAX_BLOCK_PKA_ERR` (0.05). Otherwise (typically a pKa at or
beyond the end of the sampled pH range) only pKa0 is fitted, held by its
restraint, and the limiting states on the far side get no aT or aI. Terms that
describe change between blocks mean nothing for a pKa that no block pins down.
The summary lists these sites.

The anchor site takes its value from the anchor table in every block that
contains it, so it sets the pH scale. Blocks without the anchor are placed on the
scale through the indicators they share with other blocks.

Each block is also fitted on its own. These block-alone values (pKa and limiting
shifts) are shown as points against the joint fit in the pKa and shift plots, so
a block that disagrees with the rest shows up. Near the ends of a block's pH
range, where only one or two indicators are sensitive, the block alone may fix
them poorly; its error bars then grow.

## Judging the fit without knowing the shift uncertainty

Absolute shift uncertainties are hard to know, so nothing depends on them:

* **pH discrepancy** of a shift: its residual divided by the local slope
  d(delta)/d(pH), i.e. how far in pH units the peak disagrees with the sample's
  fitted pH. Only used where the peak is pH-sensitive.
* **Possible outliers.** A shift is listed if its residual is more than
  `OUTLIER_SCALE` (5) times the typical residual of that peak in its dataset
  (1.4826 x median |r|, never below the nominal noise of the nucleus) and, where
  the peak is pH-sensitive, its pH discrepancy is above `OUTLIER_PH` (0.03).
  The report lists them under each buffer, notes other buffers flagged in the
  same sample (then the sample is the likely problem), and gives the lines that
  would exclude them. Nothing is excluded automatically.
* **Uncertainties** of fitted parameters use the observed scatter of the
  residuals, not the nominal noise in settings, which only sets the relative
  weights of the nuclei.
* **Weight cap.** A peak's pH information grows with its total shift change, so
  a 19F peak moving 10 ppm would dominate the pH scale. Peaks spanning more than
  `WEIGHT_CAP_PPM` (1 ppm) have their noise scaled up in proportion.

## Outputs (`build/`)

* `database.json`: the calibration in the form the web app reads.
* `index.html`, `<solvent>/index.html`: the report as web pages.
* `<solvent>/summary.md`: blocks, warnings, pKa parameters, and for each buffer
  its plots and a table of possible outliers.
* `<solvent>/points.csv`: every shift with its residual, pH discrepancy and
  outlier flag.
* `<solvent>/plots/pH-<dataset>.png`: NMR pH against electrode (or nominal) pH.
* `<solvent>/plots/<buffer>.png`: shifts against pH, one row per ionic strength,
  coloured by temperature, with residuals (ppb).
* `<solvent>/plots/pKa-<buffer>.png` (several blocks): apparent pKa of each site
  against temperature and against ionic strength.
* `<solvent>/plots/shifts-<buffer>.png` (several blocks): limiting shifts
  against ionic strength, as the change from T0 and I = 0.
