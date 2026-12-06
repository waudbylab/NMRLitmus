# Calibration: D2O

Anchor: phosphate pKa 2 (source: TODO).

## Blocks

| block | anchored | shifts | outliers | median pH discrepancy |
|---|---|---|---|---|
| 2026-d2o 298 K 0.03 M | yes | 781 | 68 | 0.008 |

pH discrepancy: how far, in pH units, a peak disagrees with its sample's fitted pH (residual ÷ dδ/dpH). Outlier: pH discrepancy above 0.05, or residual above 6x the typical residual of that nucleus.

## Checks

### 2026-d2o 298 K 0.03 M

![check](plots/check-2026-d2o-298K-0.03M.png)

![removal](plots/removal-2026-d2o-298K-0.03M.png)

**Check F_TFP_2 first.** It is the only peak whose removal clearly improves the others, so outliers in other peaks may just be its side effects. Fix it, then re-run.

To exclude, add to this block in `data/datasets/2026-d2o/dataset.toml` (uncomment what you have checked, and give the reason):

```toml
exclude = [
  { label = "F_TFP_2", samples = [10, 11, 12, 13, 14, 15, 16, 17], reason = "..." },  # transition only, samples 10-17
  # { label = "F_TFP_2", reason = "..." },  # or the whole peak
]
```

## Warnings

- 2026-d2o 298 K 0.03 M: sample 1 has no informative indicator; its pH is undetermined
- caco pKa 1: poorly determined by the data (1.90 ± 0.42, against the rough value 1.85 ± 0.5 in the buffer file).
- gly pKa 1: poorly determined by the data (2.42 ± 0.50, against the rough value 2.42 ± 0.5 in the buffer file).
- phosphate pKa 1: poorly determined by the data (2.14 ± 0.10, against the rough value 2.15 ± 0.1 in the buffer file).
- phosphate pKa 3: poorly determined by the data (12.30 ± 0.10, against the rough value 12.3 ± 0.1 in the buffer file).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.968 ± 0.0042 |  |  |  |  |
| bAla | 1 | 3.749 ± 0.0081 |  |  |  |  |
| bAla | 2 | 10.08 ± 0.079 |  |  |  |  |
| BTP | 1 | 6.919 ± 0.003 |  |  |  |  |
| BTP | 2 | 9.126 ± 0.013 |  |  |  |  |
| caco | 1 | 1.897 ± 0.42 |  |  |  | poorly determined by data |
| caco | 2 | 6.447 ± 0.0028 |  |  |  |  |
| chloroacetate | 1 | 3.054 ± 0.041 |  |  |  |  |
| cyanoacetate | 1 | 2.719 ± 0.088 |  |  |  |  |
| DFHBA | 1 | 3.074 ± 0.04 |  |  |  |  |
| DFHBA | 2 | 8.578 ± 0.0035 |  |  |  |  |
| formate | 1 | 3.936 ± 0.0078 |  |  |  |  |
| gly | 1 | 2.418 ± 0.5 |  |  |  | poorly determined by data |
| gly | 2 | 9.826 ± 0.044 |  |  |  |  |
| imid | 1 | 7.177 ± 0.0025 |  |  |  |  |
| malate | 1 | 2.334 ± 0.21 |  |  |  |  |
| malate | 2 | 6.335 ± 0.0029 |  |  |  |  |
| metimid | 1 | 8.077 ± 0.0031 |  |  |  |  |
| phosphate | 1 | 2.142 ± 0.1 |  |  |  | poorly determined by data |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.3 ± 0.1 |  |  |  | poorly determined by data |
| piperazine | 1 | 5.582 ± 0.0029 |  |  |  |  |
| piperazine | 2 | 9.721 ± 0.048 |  |  |  |  |
| succinate | 1 | 4.404 ± 0.013 |  |  |  |  |
| succinate | 2 | 5.812 ± 0.0098 |  |  |  |  |
| TFP | 1 | 7.329 ± 0.003 |  |  |  |  |
| tris | 1 | 8.326 ± 0.004 |  |  |  |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals.

## Plots

Points: observed shifts at the fitted pH; outliers in red. Lines: fit.

![pH-2026-d2o](plots/pH-2026-d2o.png)
![acetate](plots/acetate.png)
![bAla](plots/bAla.png)
![BTP](plots/BTP.png)
![caco](plots/caco.png)
![chloroacetate](plots/chloroacetate.png)
![cyanoacetate](plots/cyanoacetate.png)
![DFHBA](plots/DFHBA.png)
![formate](plots/formate.png)
![gly](plots/gly.png)
![imid](plots/imid.png)
![malate](plots/malate.png)
![metimid](plots/metimid.png)
![phosphate](plots/phosphate.png)
![piperazine](plots/piperazine.png)
![succinate](plots/succinate.png)
![TFP](plots/TFP.png)
![tris](plots/tris.png)
