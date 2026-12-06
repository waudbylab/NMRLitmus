# Calibration: D2O

Anchor: phosphate pKa 2 (source: TODO).

Quality is judged by the **pH discrepancy** of each shift: its residual divided by the local slope d(delta)/d(pH), i.e. how far in pH units the peak disagrees with the sample's fitted pH (only where the peak is pH-sensitive). No absolute shift uncertainty is assumed: parameter uncertainties use the observed scatter of the residuals (5.24 x the nominal values in settings).

## Suggested actions

From each block's own fit. Check each item in the spectra (stack.pdf, peaks/) before excluding anything, and make one change at a time: a single bad peak distorts the whole block, so other problems may disappear once it is dealt with.

### 2026-d2o 298 K 0.03 M

Median pH discrepancy: 0.021.

Removing **F_TFP_2** brings the other peaks into agreement (median pH discrepancy 0.021 → 0.007). Check this peak first, then re-run.

| peak removed | median pH discrepancy of the rest |
|---|---|
| F_TFP_2 | 0.007 |
| P_phosphate_1 | 0.017 |
| F_TFP_1 | 0.018 |
| H_TFP_1 | 0.018 |
| H_imid_2 | 0.019 |
| H_metimid_1 | 0.020 |
| H_BTP_1 | 0.020 |
| H_imid_1 | 0.020 |

To exclude, add to the `[[block]]` at 298 K, 0.03 M in `data/datasets/2026-d2o/dataset.toml`, giving the reason you found:

```toml
exclude = [
  { label = "F_TFP_2", reason = "..." },
]
```

## Warnings

- phosphate pKa 1: fitted 5.76, far from its rough value 2.15 ± 0.1. This usually means something else in the data is wrong.
- bAla pKa 2: restraint-dominated (uncertainty 0.50)
- caco pKa 1: restraint-dominated (uncertainty 0.40)
- gly pKa 1: restraint-dominated (uncertainty 0.50)
- malate pKa 1: restraint-dominated (uncertainty 0.27)
- phosphate pKa 1: restraint-dominated (uncertainty 0.06)
- phosphate pKa 3: restraint-dominated (uncertainty 0.10)

## Blocks

| block | anchored | shifts | outliers | median pH discrepancy | largest pH difference, block fit vs calibration |
|---|---|---|---|---|---|
| 2026-d2o 298 K 0.03 M | yes | 781 | 125 | 0.022 | 0.024 |

## Resonances

| resonance | shifts | typical residual (ppm) | median pH discrepancy | outliers |
|---|---|---|---|---|
| F_DFHBA_1 | 32 | 0.0138 | 0.008 | 3 |
| F_TFP_1 | 32 | 0.0764 | 0.227 | 13 |
| F_TFP_2 | 32 | 0.1584 | 0.104 | 12 |
| H_acetate_1 | 32 | 0.0001 | 0.006 | 0 |
| H_bAla_1 | 32 | 0.0003 | 0.004 | 0 |
| H_bAla_2 | 31 | 0.0005 | 0.016 | 2 |
| H_BTP_1 | 32 | 0.0045 | 0.037 | 7 |
| H_BTP_2 | 32 | 0.0055 | 0.017 | 5 |
| H_BTP_3 | 32 | 0.0021 | 0.027 | 7 |
| H_caco_1 | 32 | 0.0047 | 0.031 | 5 |
| H_chloroacetate_1 | 32 | 0.0002 | 0.003 | 0 |
| H_cyanoacetate_1 | 25 | 0.0037 | 0.006 | 4 |
| H_DFHBA_1 | 31 | 0.0029 | 0.011 | 4 |
| H_formate_1 | 32 | 0.0002 | 0.006 | 0 |
| H_gly_1 | 23 | 0.0005 | 0.007 | 0 |
| H_imid_1 | 31 | 0.0101 | 0.076 | 8 |
| H_imid_2 | 32 | 0.0040 | 0.076 | 8 |
| H_malate_1 | 32 | 0.0031 | 0.009 | 4 |
| H_metimid_1 | 32 | 0.0016 | 0.038 | 6 |
| H_metimid_2 | 32 | 0.0017 | 0.033 | 5 |
| H_piperazine_1 | 32 | 0.0021 | 0.009 | 4 |
| H_succinate_1 | 32 | 0.0006 | 0.004 | 1 |
| H_TFP_1 | 32 | 0.0054 | 0.130 | 11 |
| H_tris_1 | 32 | 0.0011 | 0.020 | 5 |
| P_phosphate_1 | 32 | 0.0277 | 0.083 | 11 |

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | note |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.623 ± 0.019 |  |  |  |  |
| bAla | 1 | 3.393 ± 0.027 |  |  |  |  |
| bAla | 2 | 11.47 ± 0.5 |  |  |  | restraint-dominated |
| BTP | 1 | 6.833 ± 0.015 |  |  |  |  |
| BTP | 2 | 8.958 ± 0.021 |  |  |  |  |
| caco | 1 | 1.75 ± 0.4 |  |  |  | restraint-dominated |
| caco | 2 | 6.159 ± 0.014 |  |  |  |  |
| chloroacetate | 1 | 2.701 ± 0.068 |  |  |  |  |
| cyanoacetate | 1 | 2.373 ± 0.13 |  |  |  |  |
| DFHBA | 1 | 2.718 ± 0.063 |  |  |  |  |
| DFHBA | 2 | 8.342 ± 0.013 |  |  |  |  |
| formate | 1 | 3.581 ± 0.027 |  |  |  |  |
| gly | 1 | 2.414 ± 0.5 |  |  |  | restraint-dominated |
| gly | 2 | 9.926 ± 0.045 |  |  |  |  |
| imid | 1 | 7.061 ± 0.012 |  |  |  |  |
| malate | 1 | 2.083 ± 0.27 |  |  |  | restraint-dominated |
| malate | 2 | 6.013 ± 0.014 |  |  |  |  |
| metimid | 1 | 7.858 ± 0.013 |  |  |  |  |
| phosphate | 1 | 5.76 ± 0.064 |  |  |  | restraint-dominated |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.24 ± 0.1 |  |  |  | restraint-dominated |
| piperazine | 1 | 5.235 ± 0.014 |  |  |  |  |
| piperazine | 2 | 9.759 ± 0.048 |  |  |  |  |
| succinate | 1 | 4.049 ± 0.06 |  |  |  |  |
| succinate | 2 | 5.474 ± 0.044 |  |  |  |  |
| TFP | 1 | 6.955 ± 0.012 |  |  |  |  |
| tris | 1 | 8.092 ± 0.015 |  |  |  |  |

T0 = 298.15 K.

## Plots

Points: observed shifts at the calibration pH. Solid lines: calibration. Dashed lines: each block's own fit. Lower panels: residuals.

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
