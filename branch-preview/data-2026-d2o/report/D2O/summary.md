# Calibration: D2O

Anchor: phosphate pKa 2 (source: TODO).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-d2o 283 K 0.03 M | 604 | 6 | 0.021 |
| 2025-mitala-d2o 298 K 0.03 M | 608 | 5 | 0.012 |
| 2025-mitala-d2o 310 K 0.03 M | 605 | 4 | 0.014 |
| 2025-mitala-d2o 320 K 0.03 M | 607 | 10 | 0.016 |
| 2025-mitala-d2o 283 K 0.18 M | 588 | 15 | 0.022 |
| 2025-mitala-d2o 298 K 0.18 M | 590 | 5 | 0.017 |
| 2025-mitala-d2o 310 K 0.18 M | 591 | 9 | 0.015 |
| 2025-mitala-d2o 320 K 0.18 M | 593 | 6 | 0.020 |
| 2025-mitala-d2o 283 K 0.33 M | 586 | 7 | 0.024 |
| 2025-mitala-d2o 298 K 0.33 M | 589 | 4 | 0.020 |
| 2025-mitala-d2o 310 K 0.33 M | 559 | 4 | 0.018 |
| 2025-mitala-d2o 320 K 0.33 M | 559 | 5 | 0.020 |
| 2026-cerka-d2o 283 K 0.03 M | 749 | 10 | 0.020 |
| 2026-cerka-d2o 283 K 0.18 M | 745 | 15 | 0.026 |
| 2026-cerka-d2o 283 K 0.33 M | 751 | 7 | 0.020 |
| 2026-cerka-d2o 298 K 0.03 M | 753 | 4 | 0.011 |
| 2026-cerka-d2o 298 K 0.18 M | 750 | 5 | 0.020 |
| 2026-cerka-d2o 298 K 0.33 M | 747 | 4 | 0.013 |
| 2026-cerka-d2o 310 K 0.03 M | 755 | 3 | 0.011 |
| 2026-cerka-d2o 310 K 0.18 M | 747 | 5 | 0.018 |
| 2026-cerka-d2o 310 K 0.33 M | 748 | 10 | 0.012 |
| 2026-cerka-d2o 323 K 0.03 M | 750 | 13 | 0.016 |
| 2026-cerka-d2o 323 K 0.18 M | 715 | 22 | 0.022 |
| 2026-cerka-d2o 323 K 0.33 M | 712 | 12 | 0.017 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-d2o](plots/pH-2025-mitala-d2o.png)
![pH-2026-cerka-d2o](plots/pH-2026-cerka-d2o.png)

## Warnings

- 2025-mitala-d2o 320 K 0.03 M: sample 1 has no informative indicator; its pH is undetermined
- 2025-mitala-d2o 320 K 0.33 M: sample 61 has no informative indicator; its pH is undetermined
- phosphate pKa 1: fitted 6.43, far from its rough value 2.15 ± 0.1; usually a sign that something else in the data is wrong.
- phosphate pKa 3: fitted 10.93, far from its rough value 12.3 ± 0.1; usually a sign that something else in the data is wrong.
- cacodylate pKa 1: no single block determines it (best ± 0.30), so only pKa0 is fitted, held by the restraint.
- maleate pKa 1: no single block determines it (best ± 0.15), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 1: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 3: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.
- bAla pKa 2: no single block determines it (best ± 0.06), so only pKa0 is fitted, held by the restraint.

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.655 ± 0.0064 | -29.07 ± 0.32 | -0.1878 ± 0.032 | -0.1371 ± 0.019 |  |
| ADA | 1 | 2.397 ± 0.022 | -33.29 ± 1.2 | -1.609 ± 0.11 | 0.009297 ± 0.056 |  |
| ADA | 2 | 6.866 ± 0.0056 | -19.68 ± 0.24 | 0.03527 ± 0.018 | -0.2989 ± 0.014 |  |
| bAla | 1 | 3.437 ± 0.0074 | -20.32 ± 0.36 | -0.5051 ± 0.039 | -0.2444 ± 0.023 |  |
| bAla | 2 | 10.24 ± 0.012 |  |  |  | no single block determines it (best ± 0.06) |
| BTP | 1 | 6.584 ± 0.0059 | 16.12 ± 0.27 | 0.0525 ± 0.021 | -0.08668 ± 0.016 |  |
| BTP | 2 | 8.858 ± 0.0066 | 5.755 ± 0.3 | 0.02069 ± 0.021 | 0.03503 ± 0.019 |  |
| cacodylate | 1 | 1.817 ± 0.023 |  |  |  | no single block determines it (best ± 0.30) |
| cacodylate | 2 | 6.132 ± 0.0057 | -33.72 ± 0.25 | 0.02312 ± 0.019 | -0.05779 ± 0.014 |  |
| chloroacetate | 1 | 2.759 ± 0.0099 | -26.05 ± 0.48 | -0.6179 ± 0.047 | -0.1186 ± 0.029 |  |
| DFHBA | 1 | 2.778 ± 0.011 | -30.81 ± 0.56 | -0.6092 ± 0.056 | -0.1637 ± 0.036 |  |
| DFHBA | 2 | 8.28 ± 0.0058 | -16.73 ± 0.26 | -0.1366 ± 0.02 | 0.03172 ± 0.015 |  |
| formate | 1 | 3.608 ± 0.0071 | -23.35 ± 0.35 | -0.7461 ± 0.037 | -0.2289 ± 0.022 |  |
| glycine | 1 | 2.273 ± 0.012 | -20.56 ± 0.46 | -0.6931 ± 0.041 | -0.1993 ± 0.025 |  |
| glycine | 2 | 9.73 ± 0.0073 | 10.03 ± 0.34 | 0.1173 ± 0.024 | -0.03102 ± 0.013 |  |
| HEPES | 1 | 2.869 ± 0.0081 | -16.32 ± 0.39 | -0.2274 ± 0.038 | 0.1897 ± 0.025 |  |
| HEPES | 2 | 7.491 ± 0.0056 | -11.55 ± 0.25 | 0.1569 ± 0.019 | 0.2169 ± 0.014 |  |
| imidazole | 1 | 6.848 ± 0.0056 | 5.007 ± 0.24 | 0.1192 ± 0.017 | 0.004219 ± 0.014 |  |
| maleate | 1 | 2.179 ± 0.02 |  |  |  | no single block determines it (best ± 0.15) |
| maleate | 2 | 6.026 ± 0.0057 | -35.05 ± 0.25 | -0.08883 ± 0.02 | -0.3046 ± 0.015 |  |
| metimid | 1 | 7.759 ± 0.0058 | 8.723 ± 0.26 | 0.1066 ± 0.02 | 0.02368 ± 0.015 |  |
| phosphate | 1 | 6.433 ± 0.0058 |  |  |  | no single block determines it (best ± 0.10) |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 10.93 ± 0.03 |  |  |  | no single block determines it (best ± 0.10) |
| piperazine | 1 | 5.246 ± 0.0057 | 0.5731 ± 0.25 | 0.1509 ± 0.019 | 0.1307 ± 0.015 |  |
| piperazine | 2 | 9.716 ± 0.0087 | 9.61 ± 0.44 | 0.2305 ± 0.028 | 0.04074 ± 0.014 |  |
| succinate | 1 | 4.122 ± 0.016 | -16.81 ± 0.96 | -0.3982 ± 0.061 | -0.2881 ± 0.063 |  |
| succinate | 2 | 5.531 ± 0.013 | -29.27 ± 0.89 | -0.01965 ± 0.037 | -0.06184 ± 0.051 |  |
| TFP | 1 | 7.126 ± 0.0058 | -19.48 ± 0.27 | 0.152 ± 0.023 | -0.1397 ± 0.016 |  |
| Tris | 1 | 8.014 ± 0.0059 | 15.79 ± 0.27 | 0.05743 ± 0.022 | -0.0751 ± 0.016 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 25 | H_acetate | 3.93 | +3.3 | 5 | -0.040 |  |
| 2025-mitala-d2o | 283 | 0.18 | 52 | H_acetate | 4.57 | -3.2 | 5 | +0.036 | formate |
| 2025-mitala-d2o | 283 | 0.18 | 55 | H_acetate | 3.88 | +3.2 | 5 | -0.038 |  |
| 2026-cerka-d2o | 283 | 0.03 | 22 | H_acetate | 4.74 | -5.4 | 11 | +0.066 |  |
| 2026-cerka-d2o | 283 | 0.03 | 24 | H_acetate | 4.11 | +2.9 | 6 | -0.030 |  |
| 2026-cerka-d2o | 283 | 0.03 | 26 | H_acetate | 3.67 | +2.7 | 5 | -0.044 |  |
| 2026-cerka-d2o | 298 | 0.03 | 22 | H_acetate | 4.95 | -3.1 | 6 | +0.035 |  |
| 2026-cerka-d2o | 298 | 0.33 | 87 | H_acetate | 4.84 | +9.8 | 20 | -0.111 |  |
| 2026-cerka-d2o | 323 | 0.33 | 88 | H_acetate | 5.08 | +3.2 | 7 | -0.031 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_acetate", samples = [25], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_acetate", samples = [52, 55], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_acetate", samples = [22, 24, 26], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_acetate", samples = [22], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_acetate", samples = [87], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_acetate", samples = [88], reason = "..." },
```

</details>

### ADA (N-(2-Acetamido)iminodiacetic acid) (ADA)

![ADA](plots/ADA.png)
![pKa-ADA](plots/pKa-ADA.png)
![shifts-ADA](plots/shifts-ADA.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_ADA_1 | 6.38 | +22.1 | 6 | -0.049 | imidazole |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_ADA_1", samples = [47], reason = "..." },
```

</details>

### β-Alanine (bAla)

![bAla](plots/bAla.png)
![pKa-bAla](plots/pKa-bAla.png)
![shifts-bAla](plots/shifts-bAla.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 283 | 0.03 | 29 | H_bAla_CH2B | 2.63 | +13.5 | 7 | -0.405 |  |
| 2026-cerka-d2o | 283 | 0.18 | 33 | H_bAla_CH2A | 9.44 | +6.5 | 6 | -0.077 |  |
| 2026-cerka-d2o | 283 | 0.18 | 34 | H_bAla_CH2A | 9.22 | +5.3 | 5 | -0.090 |  |
| 2026-cerka-d2o | 283 | 0.33 | 65 | H_bAla_CH2A | 9.34 | +5.8 | 6 | -0.078 |  |
| 2026-cerka-d2o | 310 | 0.03 | 26 | H_bAla_CH2A | 4.03 | +6.0 | 6 | -0.047 | metimid |
| 2026-cerka-d2o | 310 | 0.18 | 62 | H_bAla_CH2B | 2.68 | +9.6 | 5 | -0.459 |  |
| 2026-cerka-d2o | 323 | 0.03 | 26 | H_bAla_CH2A | 4.26 | +7.4 | 7 | -0.059 | metimid |
| 2026-cerka-d2o | 323 | 0.18 | 61 | H_bAla_CH2B | 3.28 | -11.6 | 6 | +0.286 |  |
| 2026-cerka-d2o | 323 | 0.33 | 79 | H_bAla_CH2B | 6.50 | +10.4 | 6 |  | TFP |
| 2026-cerka-d2o | 323 | 0.33 | 94 | H_bAla_CH2B | 2.82 | +10.0 | 5 |  |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_bAla_CH2B", samples = [29], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_bAla_CH2A", samples = [33, 34], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_bAla_CH2A", samples = [65], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_bAla_CH2A", samples = [26], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_bAla_CH2B", samples = [62], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_bAla_CH2A", samples = [26], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_bAla_CH2B", samples = [61], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_bAla_CH2B", samples = [79, 94], reason = "..." },
```

</details>

### Bis-tris propane (BTP)

![BTP](plots/BTP.png)
![pKa-BTP](plots/pKa-BTP.png)
![shifts-BTP](plots/shifts-BTP.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 283 | 0.03 | 3 | H_BTP_CH2A | 9.08 | +7.0 | 5 | -0.043 |  |
| 2026-cerka-d2o | 283 | 0.03 | 12 | H_BTP_CH2A | 7.05 | +9.4 | 7 | -0.054 |  |
| 2026-cerka-d2o | 283 | 0.03 | 13 | H_BTP_CH2A | 6.74 | +8.5 | 6 | -0.052 |  |
| 2026-cerka-d2o | 283 | 0.03 | 15 | H_BTP_CH2A | 6.10 | -9.1 | 7 | +0.122 |  |
| 2026-cerka-d2o | 283 | 0.03 | 17 | H_BTP_CH2B | 5.82 | -12.8 | 8 | +0.345 |  |
| 2026-cerka-d2o | 283 | 0.18 | 37 | H_BTP_CH2A | 8.60 | -16.5 | 12 | +0.113 |  |
| 2026-cerka-d2o | 283 | 0.18 | 43 | H_BTP_CH2B | 7.25 | +24.3 | 15 | -0.160 |  |
| 2026-cerka-d2o | 283 | 0.18 | 44 | H_BTP_CH2B | 6.93 | -14.0 | 9 | +0.097 | TFP |
| 2026-cerka-d2o | 283 | 0.18 | 47 | H_BTP_CH2B | 5.98 | +10.0 | 6 | -0.256 |  |
| 2026-cerka-d2o | 283 | 0.18 | 48 | H_BTP_CH2B | 6.04 | +10.1 | 6 | -0.229 |  |
| 2026-cerka-d2o | 283 | 0.18 | 43 | H_BTP_CH2C | 7.25 | -3.1 | 5 | +0.048 |  |
| 2026-cerka-d2o | 298 | 0.03 | 13 | H_BTP_CH2A | 6.97 | +7.2 | 5 | -0.041 |  |
| 2026-cerka-d2o | 298 | 0.03 | 13 | H_BTP_CH2B | 6.97 | +12.1 | 8 | -0.084 |  |
| 2026-cerka-d2o | 298 | 0.18 | 49 | H_BTP_CH2B | 5.96 | -13.3 | 8 | +0.271 | TFP |
| 2026-cerka-d2o | 298 | 0.33 | 78 | H_BTP_CH2A | 6.41 | -9.5 | 7 | +0.075 |  |
| 2026-cerka-d2o | 298 | 0.33 | 80 | H_BTP_CH2B | 6.16 | +10.4 | 7 | -0.149 |  |
| 2026-cerka-d2o | 310 | 0.33 | 82 | H_BTP_CH2A | 5.74 | -10.9 | 8 | +0.220 |  |
| 2026-cerka-d2o | 310 | 0.33 | 77 | H_BTP_CH2B | 6.95 | +20.5 | 13 | -0.133 |  |
| 2026-cerka-d2o | 310 | 0.33 | 81 | H_BTP_CH2B | 6.04 | +10.9 | 7 | -0.162 |  |
| 2026-cerka-d2o | 323 | 0.03 | 9 | H_BTP_CH2A | 8.46 | +7.4 | 5 | -0.054 |  |
| 2026-cerka-d2o | 323 | 0.03 | 12 | H_BTP_CH2A | 7.69 | -8.8 | 6 | +0.100 |  |
| 2026-cerka-d2o | 323 | 0.03 | 15 | H_BTP_CH2A | 6.72 | +9.1 | 7 | -0.049 |  |
| 2026-cerka-d2o | 323 | 0.03 | 25 | H_BTP_CH2A | 5.04 | +10.7 | 8 | -0.522 |  |
| 2026-cerka-d2o | 323 | 0.18 | 44 | H_BTP_CH2A | 7.53 | +7.8 | 6 | -0.068 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_BTP_CH2A | 6.67 | +9.6 | 7 | -0.050 | TFP, cacodylate, imidazole, maleate, metimid, succinate |
| 2026-cerka-d2o | 323 | 0.18 | 51 | H_BTP_CH2B | 5.90 | -12.9 | 8 | +0.197 | maleate, succinate |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_BTP_CH2C | 6.67 | +3.2 | 5 | -0.047 | TFP, cacodylate, imidazole, maleate, metimid, succinate |
| 2026-cerka-d2o | 323 | 0.33 | 81 | H_BTP_CH2A | 6.22 | +12.2 | 9 | -0.089 | TFP |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_BTP_CH2A", samples = [3, 12, 13, 15], reason = "..." },
  { label = "H_BTP_CH2B", samples = [17], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_BTP_CH2A", samples = [37], reason = "..." },
  { label = "H_BTP_CH2B", samples = [43, 44, 47, 48], reason = "..." },
  { label = "H_BTP_CH2C", samples = [43], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_BTP_CH2A", samples = [13], reason = "..." },
  { label = "H_BTP_CH2B", samples = [13], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_BTP_CH2B", samples = [49], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_BTP_CH2A", samples = [78], reason = "..." },
  { label = "H_BTP_CH2B", samples = [80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_BTP_CH2A", samples = [82], reason = "..." },
  { label = "H_BTP_CH2B", samples = [77, 81], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_BTP_CH2A", samples = [9, 12, 15, 25], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_BTP_CH2A", samples = [44, 47], reason = "..." },
  { label = "H_BTP_CH2B", samples = [51], reason = "..." },
  { label = "H_BTP_CH2C", samples = [47], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_BTP_CH2A", samples = [81], reason = "..." },
```

</details>

### Cacodylate (cacodylate)

![cacodylate](plots/cacodylate.png)
![pKa-cacodylate](plots/pKa-cacodylate.png)
![shifts-cacodylate](plots/shifts-cacodylate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_cacodylate | 6.18 | -13.5 | 8 | +0.082 | TFP, imidazole |
| 2025-mitala-d2o | 283 | 0.18 | 47 | H_cacodylate | 5.96 | -9.0 | 5 | +0.044 |  |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_cacodylate | 6.18 | -9.7 | 5 | +0.045 |  |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_cacodylate | 2.71 | +12.0 | 7 | -0.333 | DFHBA, HEPES, formate, glycine |
| 2025-mitala-d2o | 320 | 0.33 | 90 | H_cacodylate | 2.45 | +9.2 | 5 | -0.167 |  |
| 2026-cerka-d2o | 283 | 0.33 | 94 | H_cacodylate | 2.35 | -8.5 | 5 | +0.139 | formate |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_cacodylate | 6.30 | -12.4 | 8 | +0.055 | TFP, imidazole, succinate |
| 2026-cerka-d2o | 323 | 0.03 | 31 | H_cacodylate | 2.45 | +9.7 | 6 | -0.182 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_cacodylate | 6.67 | +22.8 | 14 | -0.107 | BTP, TFP, imidazole, maleate, metimid, succinate |
| 2026-cerka-d2o | 323 | 0.18 | 63 | H_cacodylate | 2.52 | +10.2 | 6 | -0.201 |  |
| 2026-cerka-d2o | 323 | 0.33 | 95 | H_cacodylate | 2.37 | +10.3 | 6 | -0.171 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_cacodylate", samples = [46, 47], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_cacodylate", samples = [47], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "H_cacodylate", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "H_cacodylate", samples = [90], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_cacodylate", samples = [94], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_cacodylate", samples = [80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_cacodylate", samples = [31], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_cacodylate", samples = [47, 63], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_cacodylate", samples = [95], reason = "..." },
```

</details>

### Chloroacetate (chloroacetate)

![chloroacetate](plots/chloroacetate.png)
![pKa-chloroacetate](plots/pKa-chloroacetate.png)
![shifts-chloroacetate](plots/shifts-chloroacetate.png)

No possible outliers.

### 2,6-Difluoro-4-hydroxybenzoate (DFHBA)

![DFHBA](plots/DFHBA.png)
![pKa-DFHBA](plots/pKa-DFHBA.png)
![shifts-DFHBA](plots/shifts-DFHBA.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 58 | F_DFHBA | 3.01 | -104.1 | 6 | +0.060 | HEPES |
| 2025-mitala-d2o | 283 | 0.18 | 59 | F_DFHBA | 2.67 | -88.3 | 5 | +0.035 |  |
| 2025-mitala-d2o | 283 | 0.33 | 90 | F_DFHBA | 2.20 | +114.0 | 7 | -0.043 | HEPES, glycine |
| 2025-mitala-d2o | 298 | 0.03 | 91 | F_DFHBA | 2.33 | -89.0 | 5 | +0.040 | HEPES |
| 2025-mitala-d2o | 310 | 0.03 | 91 | F_DFHBA | 2.45 | -115.2 | 7 | +0.061 | HEPES |
| 2025-mitala-d2o | 310 | 0.18 | 60 | F_DFHBA | 2.39 | -146.0 | 8 | +0.077 | HEPES, formate |
| 2025-mitala-d2o | 320 | 0.03 | 29 | F_DFHBA | 3.38 | +92.2 | 5 | -0.041 | formate |
| 2025-mitala-d2o | 320 | 0.03 | 91 | F_DFHBA | 2.71 | +151.0 | 9 | -0.080 | HEPES, cacodylate, formate, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | F_DFHBA | 2.48 | -175.0 | 10 | +0.113 | HEPES, glycine |
| 2026-cerka-d2o | 283 | 0.03 | 31 | F_DFHBA | 2.13 | +101.7 | 6 | -0.041 |  |
| 2026-cerka-d2o | 283 | 0.18 | 39 | H_DFHBA | 8.07 | +8.7 | 6 | -0.041 |  |
| 2026-cerka-d2o | 283 | 0.18 | 42 | H_DFHBA | 7.54 | +8.0 | 5 | -0.036 |  |
| 2026-cerka-d2o | 323 | 0.03 | 32 | F_DFHBA | 1.73 | +132.0 | 8 | -0.446 | formate |
| 2026-cerka-d2o | 323 | 0.18 | 39 | H_DFHBA | 8.53 | +8.6 | 6 | -0.042 |  |
| 2026-cerka-d2o | 323 | 0.33 | 96 | F_DFHBA | 1.57 | +123.0 | 7 | -0.471 | formate, glycine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_DFHBA", samples = [58, 59], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_DFHBA", samples = [90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "F_DFHBA", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "F_DFHBA", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "F_DFHBA", samples = [60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "F_DFHBA", samples = [29, 91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "F_DFHBA", samples = [60], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "F_DFHBA", samples = [31], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_DFHBA", samples = [39, 42], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "F_DFHBA", samples = [32], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_DFHBA", samples = [39], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "F_DFHBA", samples = [96], reason = "..." },
```

</details>

### Formate (formate)

![formate](plots/formate.png)
![pKa-formate](plots/pKa-formate.png)
![shifts-formate](plots/shifts-formate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 23 | H_formate | 4.51 | +2.4 | 5 | +0.072 |  |
| 2025-mitala-d2o | 283 | 0.03 | 24 | H_formate | 4.22 | +2.7 | 6 | +0.049 |  |
| 2025-mitala-d2o | 283 | 0.03 | 29 | H_formate | 2.87 | -3.8 | 9 | -0.039 |  |
| 2025-mitala-d2o | 283 | 0.03 | 30 | H_formate | 2.64 | -3.2 | 7 | -0.047 |  |
| 2025-mitala-d2o | 283 | 0.18 | 52 | H_formate | 4.57 | +2.3 | 5 | +0.096 | acetate |
| 2025-mitala-d2o | 283 | 0.18 | 53 | H_formate | 4.41 | +2.8 | 6 | +0.084 |  |
| 2025-mitala-d2o | 283 | 0.18 | 54 | H_formate | 4.19 | +2.9 | 7 | +0.057 |  |
| 2025-mitala-d2o | 283 | 0.33 | 84 | H_formate | 4.17 | +2.6 | 6 | +0.054 |  |
| 2025-mitala-d2o | 310 | 0.18 | 59 | H_formate | 2.99 | +2.5 | 6 | +0.034 |  |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_formate | 2.39 | +2.6 | 6 | +0.105 | DFHBA, HEPES |
| 2025-mitala-d2o | 310 | 0.33 | 90 | H_formate | 2.37 | +2.5 | 6 | +0.097 |  |
| 2025-mitala-d2o | 320 | 0.03 | 29 | H_formate | 3.38 | -3.3 | 8 | -0.038 | DFHBA |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_formate | 2.71 | -3.9 | 9 | -0.144 | DFHBA, HEPES, cacodylate, glycine |
| 2025-mitala-d2o | 320 | 0.33 | 89 | H_formate | 3.09 | +2.9 | 7 | +0.044 |  |
| 2026-cerka-d2o | 283 | 0.18 | 61 | H_formate | 2.70 | -2.8 | 5 | -0.033 |  |
| 2026-cerka-d2o | 283 | 0.33 | 93 | H_formate | 2.65 | -4.4 | 9 | -0.053 |  |
| 2026-cerka-d2o | 283 | 0.33 | 94 | H_formate | 2.35 | -2.9 | 6 | -0.057 | cacodylate |
| 2026-cerka-d2o | 298 | 0.18 | 64 | H_formate | 1.72 | +2.8 | 5 |  |  |
| 2026-cerka-d2o | 323 | 0.03 | 32 | H_formate | 1.73 | -3.9 | 8 |  | DFHBA |
| 2026-cerka-d2o | 323 | 0.18 | 64 | H_formate | 1.68 | -3.0 | 6 |  |  |
| 2026-cerka-d2o | 323 | 0.33 | 96 | H_formate | 1.57 | -4.8 | 10 |  | DFHBA, glycine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_formate", samples = [23, 24, 29, 30], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_formate", samples = [52, 53, 54], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_formate", samples = [84], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_formate", samples = [59, 60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_formate", samples = [90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "H_formate", samples = [29, 91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "H_formate", samples = [89], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_formate", samples = [61], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_formate", samples = [93, 94], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_formate", samples = [64], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_formate", samples = [32], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_formate", samples = [64], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_formate", samples = [96], reason = "..." },
```

</details>

### Glycine (glycine)

![glycine](plots/glycine.png)
![pKa-glycine](plots/pKa-glycine.png)
![shifts-glycine](plots/shifts-glycine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_glycine | 2.20 | +10.4 | 7 | -0.057 | DFHBA, HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_glycine | 2.71 | +10.8 | 7 | -0.082 | DFHBA, HEPES, cacodylate, formate |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_glycine | 2.48 | -9.6 | 6 | +0.077 | DFHBA, HEPES |
| 2026-cerka-d2o | 323 | 0.33 | 96 | H_glycine | 1.57 | +7.0 | 6 | -0.226 | DFHBA, formate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_glycine", samples = [90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "H_glycine", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "H_glycine", samples = [60], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_glycine", samples = [96], reason = "..." },
```

</details>

### HEPES (HEPES)

![HEPES](plots/HEPES.png)
![pKa-HEPES](plots/pKa-HEPES.png)
![shifts-HEPES](plots/shifts-HEPES.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 27 | H_HEPES_2 | 3.49 | -8.9 | 6 | +0.121 |  |
| 2025-mitala-d2o | 283 | 0.18 | 58 | H_HEPES_2 | 3.01 | +8.2 | 6 | -0.067 | DFHBA |
| 2025-mitala-d2o | 283 | 0.18 | 37 | H_HEPES_4 | 8.39 | +4.5 | 11 |  |  |
| 2025-mitala-d2o | 283 | 0.33 | 89 | H_HEPES_2 | 2.64 | +9.2 | 7 | -0.085 |  |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_2 | 2.20 | +10.2 | 7 | -0.160 | DFHBA, glycine |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_3 | 2.20 | -11.2 | 14 | +0.046 | DFHBA, glycine |
| 2025-mitala-d2o | 298 | 0.03 | 29 | H_HEPES_2 | 3.00 | -7.5 | 5 | +0.057 |  |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_HEPES_2 | 2.74 | -10.7 | 8 | +0.084 |  |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_2 | 2.33 | -13.7 | 10 | +0.163 | DFHBA |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_3 | 2.33 | +9.5 | 12 | -0.039 | DFHBA |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_2 | 2.45 | -19.7 | 14 | +0.230 | DFHBA |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_3 | 2.45 | +12.9 | 16 | -0.057 | DFHBA |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_4 | 2.45 | -3.0 | 7 | +0.036 | DFHBA |
| 2025-mitala-d2o | 310 | 0.18 | 34 | H_HEPES_2 | 9.41 | +9.1 | 7 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_2 | 2.39 | -8.8 | 6 | +0.134 | DFHBA, formate |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_3 | 2.39 | +8.2 | 10 | -0.044 | DFHBA, formate |
| 2025-mitala-d2o | 320 | 0.03 | 28 | H_HEPES_2 | 3.69 | -7.3 | 5 | +0.073 |  |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_2 | 2.71 | +85.9 | 62 | -0.810 | DFHBA, cacodylate, formate, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_3 | 2.71 | -49.5 | 61 | +0.195 | DFHBA, cacodylate, formate, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_4 | 2.71 | +9.1 | 23 | -0.098 | DFHBA, cacodylate, formate, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_2 | 2.48 | -15.7 | 11 | +0.239 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_3 | 2.48 | +12.1 | 15 | -0.071 | DFHBA, glycine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_HEPES_2", samples = [27], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_HEPES_2", samples = [58], reason = "..." },
  { label = "H_HEPES_4", samples = [37], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_HEPES_2", samples = [89, 90], reason = "..." },
  { label = "H_HEPES_3", samples = [90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_HEPES_2", samples = [29, 30, 91], reason = "..." },
  { label = "H_HEPES_3", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_HEPES_2", samples = [91], reason = "..." },
  { label = "H_HEPES_3", samples = [91], reason = "..." },
  { label = "H_HEPES_4", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_HEPES_2", samples = [34, 60], reason = "..." },
  { label = "H_HEPES_3", samples = [60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "H_HEPES_2", samples = [28, 91], reason = "..." },
  { label = "H_HEPES_3", samples = [91], reason = "..." },
  { label = "H_HEPES_4", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "H_HEPES_2", samples = [60], reason = "..." },
  { label = "H_HEPES_3", samples = [60], reason = "..." },
```

</details>

### Imidazole (imidazole)

![imidazole](plots/imidazole.png)
![pKa-imidazole](plots/pKa-imidazole.png)
![shifts-imidazole](plots/shifts-imidazole.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H2 | 6.43 | -11.1 | 6 | +0.031 |  |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H2 | 6.18 | -10.7 | 6 | +0.044 | TFP, cacodylate |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_imidazole_H2 | 6.43 | -11.2 | 6 | +0.030 | TFP |
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_imidazole_H2 | 6.38 | -41.9 | 22 | +0.115 | ADA |
| 2025-mitala-d2o | 310 | 0.33 | 78 | H_imidazole_H2 | 6.20 | +10.2 | 5 | -0.037 |  |
| 2025-mitala-d2o | 320 | 0.33 | 78 | H_imidazole_H2 | 6.34 | +13.1 | 7 | -0.037 |  |
| 2025-mitala-d2o | 320 | 0.33 | 79 | H_imidazole_H2 | 6.10 | +11.6 | 6 | -0.048 | piperazine |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_imidazole_H2 | 6.30 | +24.2 | 13 | -0.076 | TFP, cacodylate, succinate |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_imidazole_H4H5 | 6.30 | -7.8 | 7 | +0.063 | TFP, cacodylate, succinate |
| 2026-cerka-d2o | 323 | 0.03 | 3 | H_imidazole_H2 | 9.42 | +9.9 | 5 |  |  |
| 2026-cerka-d2o | 323 | 0.03 | 17 | H_imidazole_H2 | 6.40 | +13.0 | 7 | -0.031 |  |
| 2026-cerka-d2o | 323 | 0.18 | 34 | H_imidazole_H2 | 9.63 | -11.3 | 6 |  |  |
| 2026-cerka-d2o | 323 | 0.18 | 41 | H_imidazole_H2 | 8.35 | -24.3 | 13 | +0.357 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_imidazole_H2 | 6.67 | -28.7 | 15 | +0.058 | BTP, TFP, cacodylate, maleate, metimid, succinate |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_imidazole_H4H5 | 6.67 | +13.3 | 12 | -0.070 | BTP, TFP, cacodylate, maleate, metimid, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_imidazole_H2", samples = [45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_imidazole_H2", samples = [46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_imidazole_H2", samples = [47], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_imidazole_H2", samples = [78], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "H_imidazole_H2", samples = [78, 79], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_imidazole_H2", samples = [80], reason = "..." },
  { label = "H_imidazole_H4H5", samples = [80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_imidazole_H2", samples = [3, 17], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_imidazole_H2", samples = [34, 41, 47], reason = "..." },
  { label = "H_imidazole_H4H5", samples = [47], reason = "..." },
```

</details>

### Maleate (maleate)

![maleate](plots/maleate.png)
![pKa-maleate](plots/pKa-maleate.png)
![shifts-maleate](plots/shifts-maleate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 48 | H_maleate | 5.64 | -10.0 | 5 | +0.062 |  |
| 2025-mitala-d2o | 310 | 0.18 | 48 | H_maleate | 6.04 | -9.4 | 5 | +0.050 |  |
| 2025-mitala-d2o | 320 | 0.18 | 48 | H_maleate | 6.18 | -9.9 | 5 | +0.050 |  |
| 2025-mitala-d2o | 320 | 0.18 | 49 | H_maleate | 6.02 | -9.4 | 5 | +0.046 |  |
| 2026-cerka-d2o | 283 | 0.18 | 51 | H_maleate | 5.30 | +9.7 | 6 | -0.051 | succinate |
| 2026-cerka-d2o | 283 | 0.33 | 83 | H_maleate | 5.18 | +8.1 | 5 | -0.043 |  |
| 2026-cerka-d2o | 298 | 0.18 | 50 | H_maleate | 5.65 | +8.4 | 5 | -0.043 |  |
| 2026-cerka-d2o | 298 | 0.18 | 51 | H_maleate | 5.52 | +11.0 | 7 | -0.057 |  |
| 2026-cerka-d2o | 298 | 0.33 | 83 | H_maleate | 5.41 | +9.5 | 6 | -0.050 |  |
| 2026-cerka-d2o | 310 | 0.18 | 50 | H_maleate | 5.84 | +9.1 | 6 | -0.045 |  |
| 2026-cerka-d2o | 310 | 0.18 | 51 | H_maleate | 5.71 | +11.8 | 7 | -0.060 |  |
| 2026-cerka-d2o | 310 | 0.33 | 83 | H_maleate | 5.61 | +10.6 | 7 | -0.055 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_maleate | 6.67 | +18.1 | 11 | -0.139 | BTP, TFP, cacodylate, imidazole, metimid, succinate |
| 2026-cerka-d2o | 323 | 0.18 | 50 | H_maleate | 6.03 | +9.1 | 6 | -0.044 |  |
| 2026-cerka-d2o | 323 | 0.18 | 51 | H_maleate | 5.90 | +12.2 | 8 | -0.062 | BTP, succinate |
| 2026-cerka-d2o | 323 | 0.33 | 83 | H_maleate | 5.79 | +9.7 | 6 | -0.050 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_maleate", samples = [48], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_maleate", samples = [48], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "H_maleate", samples = [48, 49], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_maleate", samples = [51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_maleate", samples = [83], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_maleate", samples = [50, 51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_maleate", samples = [83], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_maleate", samples = [50, 51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_maleate", samples = [83], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_maleate", samples = [47, 50, 51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_maleate", samples = [83], reason = "..." },
```

</details>

### 2-Methylimidazole (metimid)

![metimid](plots/metimid.png)
![pKa-metimid](plots/pKa-metimid.png)
![shifts-metimid](plots/shifts-metimid.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 283 | 0.33 | 77 | H_metimid_CH3 | 6.52 | -6.0 | 12 | +0.294 |  |
| 2026-cerka-d2o | 310 | 0.03 | 7 | H_metimid_CH3 | 8.43 | +8.7 | 17 | -0.098 |  |
| 2026-cerka-d2o | 310 | 0.03 | 26 | H_metimid_CH3 | 4.03 | +3.1 | 6 |  | bAla |
| 2026-cerka-d2o | 310 | 0.18 | 44 | H_metimid_CH3 | 7.35 | -14.0 | 28 | +0.122 |  |
| 2026-cerka-d2o | 323 | 0.03 | 13 | H_metimid_CH3 | 7.38 | -4.8 | 10 | +0.037 |  |
| 2026-cerka-d2o | 323 | 0.03 | 26 | H_metimid_CH3 | 4.26 | -11.9 | 24 |  | bAla |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_metimid_CH3 | 6.67 | +3.1 | 6 | -0.072 | BTP, TFP, cacodylate, imidazole, maleate, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_metimid_CH3", samples = [77], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_metimid_CH3", samples = [7, 26], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_metimid_CH3", samples = [44], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_metimid_CH3", samples = [13, 26], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_metimid_CH3", samples = [47], reason = "..." },
```

</details>

### Phosphate (phosphate)

![phosphate](plots/phosphate.png)
![pKa-phosphate](plots/pKa-phosphate.png)
![shifts-phosphate](plots/shifts-phosphate.png)

No possible outliers.

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 298 | 0.33 | 78 | H_piperazine | 6.03 | +12.2 | 5 | -0.050 |  |
| 2025-mitala-d2o | 298 | 0.33 | 79 | H_piperazine | 5.79 | +14.9 | 6 | -0.054 |  |
| 2025-mitala-d2o | 298 | 0.33 | 80 | H_piperazine | 5.53 | +13.1 | 5 | -0.049 |  |
| 2025-mitala-d2o | 310 | 0.33 | 79 | H_piperazine | 5.96 | +13.9 | 6 | -0.054 |  |
| 2025-mitala-d2o | 310 | 0.33 | 80 | H_piperazine | 5.70 | +13.6 | 6 | -0.048 |  |
| 2025-mitala-d2o | 320 | 0.33 | 79 | H_piperazine | 6.10 | +13.1 | 5 | -0.057 | imidazole |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_piperazine", samples = [78, 79, 80], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_piperazine", samples = [79, 80], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "H_piperazine", samples = [79], reason = "..." },
```

</details>

### Succinate (succinate)

![succinate](plots/succinate.png)
![pKa-succinate](plots/pKa-succinate.png)
![shifts-succinate](plots/shifts-succinate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 283 | 0.18 | 51 | H_succinate | 5.30 | +2.3 | 6 | -0.036 | maleate |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_succinate | 6.30 | -2.3 | 6 | +0.081 | TFP, cacodylate, imidazole |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_succinate | 6.67 | +2.8 | 7 | -0.122 | BTP, TFP, cacodylate, imidazole, maleate, metimid |
| 2026-cerka-d2o | 323 | 0.18 | 51 | H_succinate | 5.90 | +3.1 | 8 | -0.038 | BTP, maleate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_succinate", samples = [51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_succinate", samples = [80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_succinate", samples = [47, 51], reason = "..." },
```

</details>

### 2,4,6-Trifluorophenol (TFP)

![TFP](plots/TFP.png)
![pKa-TFP](plots/pKa-TFP.png)
![shifts-TFP](plots/shifts-TFP.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 46 | F_TFP_para | 6.18 | -115.3 | 6 | +0.031 | cacodylate, imidazole |
| 2025-mitala-d2o | 283 | 0.33 | 77 | F_TFP_para | 6.07 | +140.7 | 7 | -0.043 |  |
| 2025-mitala-d2o | 298 | 0.18 | 44 | F_TFP_para | 6.83 | -175.1 | 8 | +0.030 |  |
| 2025-mitala-d2o | 298 | 0.18 | 45 | F_TFP_para | 6.67 | -175.8 | 8 | +0.033 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | F_TFP_para | 6.43 | -146.3 | 7 | +0.036 | imidazole |
| 2025-mitala-d2o | 298 | 0.33 | 71 | F_TFP_para | 7.54 | -126.0 | 6 | +0.033 |  |
| 2026-cerka-d2o | 283 | 0.18 | 44 | F_TFP_ortho | 6.93 | +65.6 | 5 | -0.054 | BTP |
| 2026-cerka-d2o | 298 | 0.03 | 15 | H_TFP | 6.33 | -10.5 | 6 | +0.193 |  |
| 2026-cerka-d2o | 298 | 0.18 | 49 | F_TFP_para | 5.96 | +85.1 | 6 | -0.045 | BTP |
| 2026-cerka-d2o | 310 | 0.18 | 37 | F_TFP_para | 8.76 | +86.3 | 6 |  |  |
| 2026-cerka-d2o | 310 | 0.33 | 75 | H_TFP | 7.57 | -10.2 | 6 | +0.136 |  |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_TFP | 6.30 | +10.7 | 6 | -0.205 | cacodylate, imidazole, succinate |
| 2026-cerka-d2o | 323 | 0.03 | 16 | H_TFP | 6.78 | +12.4 | 7 | -0.162 |  |
| 2026-cerka-d2o | 323 | 0.18 | 45 | F_TFP_ortho | 7.24 | +69.1 | 5 | -0.050 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | F_TFP_ortho | 6.67 | +108.2 | 8 | -0.111 | BTP, cacodylate, imidazole, maleate, metimid, succinate |
| 2026-cerka-d2o | 323 | 0.18 | 48 | H_TFP | 6.66 | +13.7 | 8 | -0.188 |  |
| 2026-cerka-d2o | 323 | 0.33 | 79 | H_TFP | 6.50 | -13.1 | 8 | +0.217 | bAla |
| 2026-cerka-d2o | 323 | 0.33 | 81 | H_TFP | 6.22 | -13.4 | 8 | +0.352 | BTP |
| 2026-cerka-d2o | 323 | 0.33 | 89 | H_TFP | 5.21 | +9.9 | 6 |  |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_TFP_para", samples = [46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_TFP_para", samples = [77], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "F_TFP_para", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "F_TFP_para", samples = [71], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_TFP_ortho", samples = [44], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_TFP", samples = [15], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "F_TFP_para", samples = [49], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "F_TFP_para", samples = [37], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_TFP", samples = [75, 80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_TFP", samples = [16], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "F_TFP_ortho", samples = [45, 47], reason = "..." },
  { label = "H_TFP", samples = [48], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_TFP", samples = [79, 81, 89], reason = "..." },
```

</details>

### Tris (Tris)

![Tris](plots/Tris.png)
![pKa-Tris](plots/pKa-Tris.png)
![shifts-Tris](plots/shifts-Tris.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 283 | 0.18 | 36 | H_Tris | 8.79 | -3.6 | 5 | +0.039 |  |
| 2026-cerka-d2o | 283 | 0.33 | 68 | H_Tris | 8.74 | -3.7 | 5 | +0.037 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_Tris", samples = [36], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_Tris", samples = [68], reason = "..." },
```

</details>

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
