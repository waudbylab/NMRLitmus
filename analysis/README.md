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
| `litmus/settings.py` | fixed settings: T0, shift uncertainty per nucleus, prior widths |
| `run.py` | builds everything |

## What is fitted

For each solvent, all blocks from all datasets are fitted together: the
calibration the app uses. Where a solvent has several datasets, each dataset is
also fitted on its own with the same code, and the fits are compared on a page
of their own (see Outputs), so that differences between independent
preparations can be studied rather than averaged away. The
parameters are one pH per sample per block; for each buffer site, pKa0 (at T0 and
I = 0) plus dH, dCp and b where the data span enough conditions; and for each
resonance and ionisation state, delta0 plus aT and aI likewise:

    pKa'(T, I) = pKa0 + dH h(T) + dCp c(T) - A(T) [(z-1)^2 - z^2] D(I) + b I
    delta(T, I) = delta0 + aT (T - T0) + aI I
    delta_obs   = sum over states of population x delta

Every one of these terms except delta0 has a harmonic prior, a term
((value - centre) / width)^2 in chi2. For a site the centres are rough_pKa and
zero, unless the buffer file gives others; the widths are wide defaults
(`SITE_PRIOR_WIDTH`, `SHIFT_PRIOR_WIDTH`) unless the buffer file narrows them.
Where the data determine a term the prior hardly matters. Where they do not,
typically a transition seen only at the edge of the sampled pH range, the term
stays near its centre. The summary lists the terms that their priors set
(uncertainty above `RESTRAINT_RATIO` (0.5) of the prior width). Phosphate pKa 1
and 3 have tight priors at literature values: freed, they can slide into the
anchor transition and detach the pH scale from the anchor.

The anchor site takes its value from the anchor table in every block that
contains it, so it sets the pH scale. Blocks without the anchor are placed on the
scale through the indicators they share with other blocks.

Each block is also fitted on its own. These block-alone values (pKa and limiting
shifts) are shown as points against the joint fit in the pKa and shift plots, so
a block that disagrees with the rest shows up. Near the ends of a block's pH
range, where only one or two indicators are sensitive, the block alone may fix
them poorly; its error bars then grow. The pKa table gives, for each site, the
largest gap between the joint fit and the blocks that on their own determine it
to better than `BLOCK_PKA_ERR` (0.05). An error common to every buffer, such as
a pH scale that tilts with temperature, leaves the shift residuals small; it
shows up only here.

## Judging the fit

The shift uncertainties in settings (1H 1 ppb, 19F 10 ppb, 31P 5 ppb) set how
the data weigh against the priors. Peaks are judged against their own scatter:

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
* **Uncertainties** of fitted parameters are rescaled to the observed scatter
  of the residuals.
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
* `<solvent>/<dataset>/`: where a solvent has several datasets, the same report
  for each dataset fitted on its own.
* `<solvent>/comparison/`: those fits side by side: parity plots of every fitted
  parameter of one dataset against the other (pKa0, dH, dCp, b by site; limiting
  shifts by nucleus; aT and aI), and tables of the pKa parameters and of every
  limiting shift with its aT and aI (values and uncertainties in separate
  columns, also as `pKa-parameters.csv` and `limiting-shifts.csv`), apparent pKa
  differences at the conditions every dataset measured, and limiting-shift
  differences per nucleus.
* `<solvent>/plots/pH-<dataset>.png`: NMR pH against electrode (or nominal) pH.
* `<solvent>/plots/<buffer>.png`: shifts against pH, one row per ionic strength,
  coloured by temperature, with residuals (ppb).
* `<solvent>/plots/pKa-<buffer>.png` (several blocks): apparent pKa of each site
  against temperature and against ionic strength.
* `<solvent>/plots/shifts-<buffer>.png` (several blocks): limiting shifts
  against ionic strength, as the change from T0 and I = 0.
