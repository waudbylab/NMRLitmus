# Calibration: D2O

This calibration combines 2 datasets. Each is also fitted on its own ([2025-mitala-d2o](2025-mitala-d2o/index.html), [2026-cerka-d2o](2026-cerka-d2o/index.html)), and the fits are compared in [comparison](comparison/index.html).

Anchor: phosphate pKa 2 (source: TODO).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-d2o 283 K 0.03 M | 604 | 2 | 0.013 |
| 2025-mitala-d2o 298 K 0.03 M | 608 | 4 | 0.012 |
| 2025-mitala-d2o 310 K 0.03 M | 605 | 3 | 0.011 |
| 2025-mitala-d2o 320 K 0.03 M | 607 | 6 | 0.013 |
| 2025-mitala-d2o 283 K 0.18 M | 588 | 13 | 0.016 |
| 2025-mitala-d2o 298 K 0.18 M | 590 | 11 | 0.017 |
| 2025-mitala-d2o 310 K 0.18 M | 591 | 12 | 0.017 |
| 2025-mitala-d2o 320 K 0.18 M | 593 | 13 | 0.017 |
| 2025-mitala-d2o 283 K 0.33 M | 586 | 8 | 0.018 |
| 2025-mitala-d2o 298 K 0.33 M | 589 | 5 | 0.018 |
| 2025-mitala-d2o 310 K 0.33 M | 559 | 3 | 0.016 |
| 2025-mitala-d2o 320 K 0.33 M | 559 | 8 | 0.017 |
| 2026-cerka-d2o 283 K 0.03 M | 749 | 8 | 0.011 |
| 2026-cerka-d2o 283 K 0.18 M | 745 | 14 | 0.017 |
| 2026-cerka-d2o 283 K 0.33 M | 751 | 6 | 0.012 |
| 2026-cerka-d2o 298 K 0.03 M | 753 | 3 | 0.009 |
| 2026-cerka-d2o 298 K 0.18 M | 750 | 9 | 0.018 |
| 2026-cerka-d2o 298 K 0.33 M | 747 | 9 | 0.010 |
| 2026-cerka-d2o 310 K 0.03 M | 755 | 2 | 0.009 |
| 2026-cerka-d2o 310 K 0.18 M | 747 | 14 | 0.017 |
| 2026-cerka-d2o 310 K 0.33 M | 748 | 14 | 0.010 |
| 2026-cerka-d2o 323 K 0.03 M | 750 | 9 | 0.010 |
| 2026-cerka-d2o 323 K 0.18 M | 715 | 22 | 0.016 |
| 2026-cerka-d2o 323 K 0.33 M | 712 | 9 | 0.012 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-d2o](plots/pH-2025-mitala-d2o.png)
![pH-2026-cerka-d2o](plots/pH-2026-cerka-d2o.png)

## Warnings

- 2025-mitala-d2o 320 K 0.03 M: sample 1 has no informative indicator; its pH comes mainly from the electrode reading
- 2026-cerka-d2o 323 K 0.03 M: sample 32 has no informative indicator; its pH comes mainly from the electrode reading
- phosphate pKa 1: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).
- phosphate pKa 3: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | block gap | |
|---|---|---|---|---|---|---|---|
| acetate | 1 | 4.972 ± 0.0034 | 2.444 ± 0.24 | -0.01518 ± 0.027 | 0.316 ± 0.014 | 0.064 |  |
| ADA | 1 | 2.827 ± 0.016 | -5.452 ± 1 | -0.602 ± 0.078 | 0.4362 ± 0.062 | 0.063 |  |
| ADA | 2 | 7.184 ± 0.0021 | 14.18 ± 0.14 | -0.01239 ± 0.016 | 0.1314 ± 0.0085 | 0.098 |  |
| bAla | 1 | 3.758 ± 0.0047 | 7.422 ± 0.32 | -0.1666 ± 0.035 | 0.2333 ± 0.019 | 0.069 |  |
| bAla | 2 | 10.55 ± 0.018 | 51.44 ± 1.1 | 0.004448 ± 0.037 | 0.4664 ± 0.051 | 0.869 |  |
| BTP | 1 | 6.906 ± 0.0027 | 51.29 ± 0.18 | -0.000251 ± 0.018 | 0.36 ± 0.011 | 0.078 |  |
| BTP | 2 | 9.179 ± 0.0038 | 44.69 ± 0.27 | -0.1051 ± 0.022 | 0.5249 ± 0.016 | 0.213 |  |
| cacodylate | 1 | 2.285 ± 0.019 | -4.728 ± 1 | 0.071 ± 0.064 | 0.08816 ± 0.066 |  |  |
| cacodylate | 2 | 6.448 ± 0.0023 | -0.9484 ± 0.15 | -0.01328 ± 0.017 | 0.3738 ± 0.009 | 0.062 |  |
| chloroacetate | 1 | 3.117 ± 0.0067 | -2.312 ± 0.45 | -0.06862 ± 0.044 | 0.3127 ± 0.028 | 0.129 |  |
| DFHBA | 1 | 3.14 ± 0.0083 | -6.649 ± 0.56 | 0.04699 ± 0.054 | 0.288 ± 0.035 | 0.127 |  |
| DFHBA | 2 | 8.597 ± 0.0026 | 17.68 ± 0.17 | -0.1312 ± 0.019 | 0.4813 ± 0.01 | 0.083 |  |
| formate | 1 | 3.926 ± 0.0044 | 3.569 ± 0.3 | -0.3712 ± 0.034 | 0.2549 ± 0.018 | 0.060 |  |
| glycine | 1 | 2.676 ± 0.0085 | 3.854 ± 0.51 | -0.1773 ± 0.039 | 0.1736 ± 0.032 | 0.105 |  |
| glycine | 2 | 10.02 ± 0.0043 | 46.59 ± 0.29 | -0.06618 ± 0.024 | 0.4813 ± 0.018 | 0.438 |  |
| HEPES | 1 | 3.195 ± 0.0052 | 12.18 ± 0.34 | 0.09098 ± 0.036 | 0.6797 ± 0.02 | 0.028 |  |
| HEPES | 2 | 7.807 ± 0.0022 | 22.46 ± 0.15 | 0.09624 ± 0.017 | 0.6563 ± 0.009 | 0.050 |  |
| imidazole | 1 | 7.165 ± 0.0021 | 39.04 ± 0.14 | 0.05217 ± 0.016 | 0.4379 ± 0.0083 | 0.061 |  |
| maleate | 1 | 2.618 ± 0.017 | -3.714 ± 1.1 | 0.4506 ± 0.093 | 0.3186 ± 0.071 |  |  |
| maleate | 2 | 6.346 ± 0.0024 | -1.983 ± 0.16 | -0.1039 ± 0.018 | 0.1136 ± 0.0095 | 0.049 |  |
| metimid | 1 | 8.074 ± 0.0025 | 43.22 ± 0.17 | 0.02002 ± 0.019 | 0.4627 ± 0.01 | 0.079 |  |
| phosphate | 1 | 2.162 ± 0.048 | -8.117 ± 2.9 | -0.003207 ± 0.1 | 0.004243 ± 0.099 | 0.123 | set by prior: pKa0, dH, dCp, b |
| phosphate | 2 | anchor | | | | | |
| phosphate | 3 | 12.22 ± 0.047 | 18.84 ± 2.5 | -0.008875 ± 0.095 | -0.02595 ± 0.092 | 0.339 | set by prior: pKa0, dH, dCp, b |
| piperazine | 1 | 5.565 ± 0.0023 | 34.57 ± 0.15 | 0.1394 ± 0.017 | 0.5645 ± 0.0092 | 0.087 |  |
| piperazine | 2 | 9.977 ± 0.005 | 45.14 ± 0.35 | 0.01619 ± 0.025 | 0.6002 ± 0.024 | 0.634 |  |
| succinate | 1 | 4.418 ± 0.012 | 6.011 ± 0.79 | -0.1067 ± 0.048 | 0.2197 ± 0.053 | 0.049 |  |
| succinate | 2 | 5.836 ± 0.0092 | 2.025 ± 0.63 | -0.1164 ± 0.03 | 0.3729 ± 0.042 | 0.075 |  |
| TFP | 1 | 7.446 ± 0.0026 | 14.34 ± 0.17 | 0.133 ± 0.02 | 0.296 ± 0.01 | 0.046 |  |
| Tris | 1 | 8.329 ± 0.0027 | 50.8 ± 0.18 | -0.06624 ± 0.02 | 0.3685 ± 0.011 | 0.083 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals. Block gap: the largest difference (pH units) between the joint fit and a block fitted on its own, over the blocks that determine the site to better than 0.05.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 298 | 0.33 | 87 | H_acetate | 5.31 | +9.6 | 10 | -0.108 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_acetate", samples = [87], reason = "..." },
```

</details>

### ADA (N-(2-Acetamido)iminodiacetic acid) (ADA)

![ADA](plots/ADA.png)
![pKa-ADA](plots/pKa-ADA.png)
![shifts-ADA](plots/shifts-ADA.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_ADA_1 | 6.56 | +22.2 | 6 | -0.049 | imidazole |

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
| 2026-cerka-d2o | 283 | 0.03 | 29 | H_bAla_CH2B | 3.07 | +12.3 | 12 | -0.473 |  |
| 2026-cerka-d2o | 283 | 0.03 | 30 | H_bAla_CH2B | 2.75 | +6.5 | 6 | -0.454 |  |
| 2026-cerka-d2o | 283 | 0.18 | 58 | H_bAla_CH2B | 4.75 | +8.8 | 9 | -0.280 |  |
| 2026-cerka-d2o | 283 | 0.33 | 94 | H_bAla_CH2B | 2.89 | +6.4 | 6 | -0.424 |  |
| 2026-cerka-d2o | 298 | 0.33 | 94 | H_bAla_CH2B | 2.89 | +7.0 | 7 | -0.387 |  |
| 2026-cerka-d2o | 310 | 0.03 | 26 | H_bAla_CH2A | 4.16 | +5.8 | 6 | -0.045 |  |
| 2026-cerka-d2o | 310 | 0.18 | 62 | H_bAla_CH2B | 2.89 | +10.0 | 10 | -0.480 |  |
| 2026-cerka-d2o | 310 | 0.18 | 63 | H_bAla_CH2B | 2.57 | +5.4 | 5 |  |  |
| 2026-cerka-d2o | 323 | 0.03 | 26 | H_bAla_CH2A | 4.17 | +7.1 | 7 | -0.056 | metimid |
| 2026-cerka-d2o | 323 | 0.18 | 61 | H_bAla_CH2B | 3.30 | -10.8 | 11 | +0.254 |  |
| 2026-cerka-d2o | 323 | 0.18 | 63 | H_bAla_CH2B | 2.59 | +7.0 | 7 |  |  |
| 2026-cerka-d2o | 323 | 0.33 | 79 | H_bAla_CH2B | 6.51 | +9.3 | 9 |  | TFP |
| 2026-cerka-d2o | 323 | 0.33 | 94 | H_bAla_CH2B | 2.95 | +10.5 | 11 | -0.456 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_bAla_CH2B", samples = [29, 30], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_bAla_CH2B", samples = [58], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_bAla_CH2B", samples = [94], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_bAla_CH2B", samples = [94], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_bAla_CH2A", samples = [26], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_bAla_CH2B", samples = [62, 63], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_bAla_CH2A", samples = [26], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_bAla_CH2B", samples = [61, 63], reason = "..." },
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
| 2026-cerka-d2o | 283 | 0.03 | 3 | H_BTP_CH2A | 9.84 | +7.6 | 6 | -0.051 |  |
| 2026-cerka-d2o | 283 | 0.03 | 11 | H_BTP_CH2A | 8.03 | +6.9 | 5 | -0.046 |  |
| 2026-cerka-d2o | 283 | 0.03 | 12 | H_BTP_CH2A | 7.70 | +9.2 | 7 | -0.053 |  |
| 2026-cerka-d2o | 283 | 0.03 | 13 | H_BTP_CH2A | 7.40 | +8.0 | 6 | -0.049 |  |
| 2026-cerka-d2o | 283 | 0.03 | 15 | H_BTP_CH2A | 6.75 | -9.7 | 7 | +0.131 |  |
| 2026-cerka-d2o | 283 | 0.03 | 17 | H_BTP_CH2B | 6.47 | -13.1 | 9 | +0.360 |  |
| 2026-cerka-d2o | 283 | 0.18 | 37 | H_BTP_CH2A | 9.38 | -17.1 | 13 | +0.127 |  |
| 2026-cerka-d2o | 283 | 0.18 | 43 | H_BTP_CH2B | 7.97 | +25.2 | 17 | -0.164 |  |
| 2026-cerka-d2o | 283 | 0.18 | 44 | H_BTP_CH2B | 7.65 | -13.8 | 9 | +0.094 | TFP |
| 2026-cerka-d2o | 283 | 0.18 | 47 | H_BTP_CH2B | 6.69 | +9.6 | 6 | -0.252 | phosphate |
| 2026-cerka-d2o | 283 | 0.18 | 48 | H_BTP_CH2B | 6.76 | +9.7 | 7 | -0.224 |  |
| 2026-cerka-d2o | 298 | 0.03 | 13 | H_BTP_CH2A | 7.31 | +7.1 | 5 | -0.040 |  |
| 2026-cerka-d2o | 298 | 0.03 | 13 | H_BTP_CH2B | 7.31 | +12.4 | 8 | -0.085 |  |
| 2026-cerka-d2o | 298 | 0.18 | 49 | H_BTP_CH2B | 6.36 | -13.4 | 9 | +0.274 | TFP |
| 2026-cerka-d2o | 298 | 0.33 | 78 | H_BTP_CH2A | 6.88 | -10.0 | 7 | +0.079 | phosphate |
| 2026-cerka-d2o | 298 | 0.33 | 80 | H_BTP_CH2B | 6.63 | +10.2 | 7 | -0.147 |  |
| 2026-cerka-d2o | 310 | 0.33 | 82 | H_BTP_CH2A | 5.97 | -10.9 | 8 | +0.220 |  |
| 2026-cerka-d2o | 310 | 0.33 | 77 | H_BTP_CH2B | 7.18 | +20.5 | 14 | -0.132 | phosphate |
| 2026-cerka-d2o | 310 | 0.33 | 81 | H_BTP_CH2B | 6.27 | +10.9 | 7 | -0.163 |  |
| 2026-cerka-d2o | 323 | 0.03 | 9 | H_BTP_CH2A | 8.30 | +8.3 | 6 | -0.058 |  |
| 2026-cerka-d2o | 323 | 0.03 | 12 | H_BTP_CH2A | 7.57 | -9.4 | 7 | +0.104 |  |
| 2026-cerka-d2o | 323 | 0.03 | 15 | H_BTP_CH2A | 6.60 | +9.4 | 7 | -0.051 |  |
| 2026-cerka-d2o | 323 | 0.03 | 25 | H_BTP_CH2A | 4.92 | +10.6 | 8 | -0.512 |  |
| 2026-cerka-d2o | 323 | 0.18 | 44 | H_BTP_CH2A | 7.48 | +7.1 | 5 | -0.061 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_BTP_CH2A | 6.62 | +10.4 | 8 | -0.054 | TFP, cacodylate, imidazole, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 51 | H_BTP_CH2B | 5.85 | -12.9 | 9 | +0.197 | maleate |
| 2026-cerka-d2o | 323 | 0.33 | 81 | H_BTP_CH2A | 6.23 | +12.5 | 9 | -0.091 | TFP |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_BTP_CH2A", samples = [3, 11, 12, 13, 15], reason = "..." },
  { label = "H_BTP_CH2B", samples = [17], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_BTP_CH2A", samples = [37], reason = "..." },
  { label = "H_BTP_CH2B", samples = [43, 44, 47, 48], reason = "..." },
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
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_cacodylate | 7.15 | -7.3 | 6 | +0.064 | imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_cacodylate | 6.89 | -12.5 | 10 | +0.076 | TFP, imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 47 | H_cacodylate | 6.68 | -8.0 | 7 | +0.040 |  |
| 2025-mitala-d2o | 283 | 0.18 | 48 | H_cacodylate | 6.36 | -7.2 | 6 | +0.032 | maleate |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_cacodylate | 6.83 | -8.3 | 7 | +0.047 | TFP, imidazole, phosphate |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_cacodylate | 6.58 | -9.5 | 8 | +0.044 |  |
| 2025-mitala-d2o | 320 | 0.18 | 46 | H_cacodylate | 6.74 | -7.0 | 6 | +0.036 | phosphate |
| 2025-mitala-d2o | 320 | 0.18 | 47 | H_cacodylate | 6.49 | -7.8 | 6 | +0.035 | maleate, phosphate |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_cacodylate | 6.54 | -12.7 | 11 | +0.057 | TFP, imidazole, maleate |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_cacodylate | 6.62 | +22.1 | 19 | -0.104 | BTP, TFP, imidazole, maleate, phosphate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_cacodylate", samples = [45, 46, 47, 48], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_cacodylate", samples = [46, 47], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "H_cacodylate", samples = [46, 47], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_cacodylate", samples = [80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_cacodylate", samples = [47], reason = "..." },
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
| 2025-mitala-d2o | 283 | 0.33 | 69 | F_DFHBA | 8.61 | -77.9 | 5 | +0.071 |  |
| 2025-mitala-d2o | 283 | 0.33 | 70 | F_DFHBA | 8.42 | -83.1 | 5 | +0.076 |  |
| 2025-mitala-d2o | 310 | 0.18 | 59 | F_DFHBA | 3.20 | -101.3 | 7 | +0.043 | HEPES |
| 2025-mitala-d2o | 310 | 0.18 | 60 | F_DFHBA | 2.57 | -117.6 | 8 | +0.071 | HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 91 | F_DFHBA | 2.71 | +192.8 | 13 | -0.103 | HEPES, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | F_DFHBA | 2.58 | -110.3 | 7 | +0.068 | HEPES |
| 2026-cerka-d2o | 283 | 0.18 | 39 | H_DFHBA | 8.81 | +8.7 | 6 | -0.042 |  |
| 2026-cerka-d2o | 283 | 0.18 | 42 | H_DFHBA | 8.26 | +7.1 | 5 | -0.032 |  |
| 2026-cerka-d2o | 298 | 0.18 | 39 | H_DFHBA | 8.63 | +7.2 | 5 | -0.034 |  |
| 2026-cerka-d2o | 298 | 0.18 | 40 | H_DFHBA | 8.50 | +7.0 | 5 | -0.030 |  |
| 2026-cerka-d2o | 310 | 0.18 | 39 | H_DFHBA | 8.52 | +6.8 | 5 | -0.032 |  |
| 2026-cerka-d2o | 323 | 0.18 | 39 | H_DFHBA | 8.44 | +7.4 | 5 | -0.036 |  |
| 2026-cerka-d2o | 323 | 0.18 | 41 | H_DFHBA | 8.28 | +7.5 | 6 | -0.032 | imidazole |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_DFHBA", samples = [69, 70], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "F_DFHBA", samples = [59, 60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "F_DFHBA", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "F_DFHBA", samples = [60], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_DFHBA", samples = [39, 42], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_DFHBA", samples = [39, 40], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_DFHBA", samples = [39], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_DFHBA", samples = [39, 41], reason = "..." },
```

</details>

### Formate (formate)

![formate](plots/formate.png)
![pKa-formate](plots/pKa-formate.png)
![shifts-formate](plots/shifts-formate.png)

No possible outliers.

### Glycine (glycine)

![glycine](plots/glycine.png)
![pKa-glycine](plots/pKa-glycine.png)
![shifts-glycine](plots/shifts-glycine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_glycine | 2.71 | +12.5 | 11 | -0.103 | DFHBA, HEPES |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "H_glycine", samples = [91], reason = "..." },
```

</details>

### HEPES (HEPES)

![HEPES](plots/HEPES.png)
![pKa-HEPES](plots/pKa-HEPES.png)
![shifts-HEPES](plots/shifts-HEPES.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 27 | H_HEPES_2 | 4.03 | -8.7 | 8 | +0.122 |  |
| 2025-mitala-d2o | 283 | 0.18 | 58 | H_HEPES_2 | 3.58 | +6.7 | 6 | -0.059 |  |
| 2025-mitala-d2o | 283 | 0.33 | 89 | H_HEPES_2 | 3.26 | +9.4 | 8 | -0.104 |  |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_2 | 2.67 | +11.6 | 10 |  |  |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_3 | 2.67 | -9.6 | 10 | +0.067 |  |
| 2025-mitala-d2o | 298 | 0.03 | 29 | H_HEPES_2 | 3.31 | -7.2 | 6 | +0.057 |  |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_HEPES_2 | 3.03 | -10.2 | 9 | +0.089 |  |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_2 | 2.55 | -13.2 | 12 | +0.202 |  |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_3 | 2.55 | +8.9 | 9 | -0.046 |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_2 | 2.55 | -19.1 | 17 | +0.239 |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_3 | 2.55 | +11.8 | 12 | -0.055 |  |
| 2025-mitala-d2o | 310 | 0.18 | 34 | H_HEPES_2 | 9.58 | +9.4 | 8 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 59 | H_HEPES_2 | 3.20 | -6.5 | 6 | +0.052 | DFHBA |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_2 | 2.57 | -9.3 | 8 | +0.147 | DFHBA |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_3 | 2.57 | +7.5 | 8 | -0.042 | DFHBA |
| 2025-mitala-d2o | 320 | 0.03 | 28 | H_HEPES_2 | 3.66 | -6.8 | 6 | +0.069 |  |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_2 | 2.71 | +88.5 | 77 | -0.790 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_3 | 2.71 | -48.7 | 49 | +0.179 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_4 | 2.71 | +9.5 | 9 | -0.095 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_2 | 2.58 | -15.3 | 13 | +0.203 | DFHBA |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_3 | 2.58 | +10.5 | 11 | -0.054 | DFHBA |
| 2025-mitala-d2o | 320 | 0.33 | 90 | H_HEPES_2 | 2.65 | -7.6 | 7 | +0.109 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_HEPES_2", samples = [27], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_HEPES_2", samples = [58], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_HEPES_2", samples = [89, 90], reason = "..." },
  { label = "H_HEPES_3", samples = [90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_HEPES_2", samples = [29, 30, 91], reason = "..." },
  { label = "H_HEPES_3", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_HEPES_2", samples = [91], reason = "..." },
  { label = "H_HEPES_3", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_HEPES_2", samples = [34, 59, 60], reason = "..." },
  { label = "H_HEPES_3", samples = [60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "H_HEPES_2", samples = [28, 91], reason = "..." },
  { label = "H_HEPES_3", samples = [91], reason = "..." },
  { label = "H_HEPES_4", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "H_HEPES_2", samples = [60], reason = "..." },
  { label = "H_HEPES_3", samples = [60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "H_HEPES_2", samples = [90], reason = "..." },
```

</details>

### Imidazole (imidazole)

![imidazole](plots/imidazole.png)
![pKa-imidazole](plots/pKa-imidazole.png)
![shifts-imidazole](plots/shifts-imidazole.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H2 | 7.15 | -12.1 | 7 | +0.034 | cacodylate, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H2 | 6.89 | -11.6 | 6 | +0.048 | TFP, cacodylate, phosphate |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_imidazole_H2 | 6.83 | -11.2 | 6 | +0.030 | TFP, cacodylate, phosphate |
| 2025-mitala-d2o | 310 | 0.03 | 7 | H_imidazole_H2 | 8.61 | -9.5 | 5 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_imidazole_H2 | 6.56 | -41.7 | 23 | +0.115 | ADA |
| 2025-mitala-d2o | 310 | 0.33 | 78 | H_imidazole_H2 | 6.44 | +10.3 | 6 | -0.038 |  |
| 2025-mitala-d2o | 320 | 0.33 | 78 | H_imidazole_H2 | 6.40 | +12.9 | 7 | -0.037 |  |
| 2025-mitala-d2o | 320 | 0.33 | 79 | H_imidazole_H2 | 6.16 | +11.4 | 6 | -0.047 | piperazine |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_imidazole_H2 | 6.54 | +24.5 | 14 | -0.076 | TFP, cacodylate, maleate |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_imidazole_H4H5 | 6.54 | -7.7 | 7 | +0.062 | TFP, cacodylate, maleate |
| 2026-cerka-d2o | 323 | 0.03 | 3 | H_imidazole_H2 | 9.22 | +10.7 | 6 |  |  |
| 2026-cerka-d2o | 323 | 0.03 | 17 | H_imidazole_H2 | 6.28 | +12.7 | 7 | -0.031 |  |
| 2026-cerka-d2o | 323 | 0.18 | 34 | H_imidazole_H2 | 9.49 | -10.7 | 6 |  |  |
| 2026-cerka-d2o | 323 | 0.18 | 41 | H_imidazole_H2 | 8.28 | -25.0 | 15 | +0.348 | DFHBA |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_imidazole_H2 | 6.62 | -28.2 | 17 | +0.057 | BTP, TFP, cacodylate, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_imidazole_H4H5 | 6.62 | +13.5 | 12 | -0.071 | BTP, TFP, cacodylate, maleate, phosphate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_imidazole_H2", samples = [45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_imidazole_H2", samples = [46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_imidazole_H2", samples = [7], reason = "..." },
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
| 2025-mitala-d2o | 283 | 0.18 | 48 | H_maleate | 6.36 | -9.3 | 6 | +0.058 | cacodylate |
| 2025-mitala-d2o | 283 | 0.18 | 49 | H_maleate | 6.21 | -8.4 | 5 | +0.047 |  |
| 2025-mitala-d2o | 298 | 0.18 | 48 | H_maleate | 6.27 | -8.3 | 5 | +0.047 |  |
| 2025-mitala-d2o | 298 | 0.18 | 49 | H_maleate | 6.12 | -8.6 | 5 | +0.045 |  |
| 2025-mitala-d2o | 310 | 0.18 | 48 | H_maleate | 6.21 | -9.8 | 6 | +0.052 |  |
| 2025-mitala-d2o | 310 | 0.18 | 49 | H_maleate | 6.06 | -9.1 | 5 | +0.046 |  |
| 2025-mitala-d2o | 320 | 0.18 | 47 | H_maleate | 6.49 | -8.7 | 5 | +0.058 | cacodylate, phosphate |
| 2025-mitala-d2o | 320 | 0.18 | 48 | H_maleate | 6.17 | -10.3 | 6 | +0.052 |  |
| 2025-mitala-d2o | 320 | 0.18 | 49 | H_maleate | 6.02 | -9.8 | 6 | +0.048 |  |
| 2025-mitala-d2o | 320 | 0.33 | 80 | H_maleate | 5.88 | -8.9 | 5 | +0.045 | piperazine |
| 2026-cerka-d2o | 283 | 0.18 | 50 | H_maleate | 6.14 | +8.0 | 6 | -0.043 |  |
| 2026-cerka-d2o | 283 | 0.18 | 51 | H_maleate | 6.01 | +10.0 | 8 | -0.053 | piperazine |
| 2026-cerka-d2o | 283 | 0.33 | 83 | H_maleate | 5.95 | +8.4 | 7 | -0.044 |  |
| 2026-cerka-d2o | 298 | 0.18 | 50 | H_maleate | 6.05 | +8.5 | 7 | -0.043 |  |
| 2026-cerka-d2o | 298 | 0.18 | 51 | H_maleate | 5.92 | +11.1 | 9 | -0.057 |  |
| 2026-cerka-d2o | 298 | 0.33 | 83 | H_maleate | 5.88 | +9.7 | 8 | -0.050 |  |
| 2026-cerka-d2o | 310 | 0.18 | 49 | H_maleate | 6.32 | +6.6 | 5 | -0.037 |  |
| 2026-cerka-d2o | 310 | 0.18 | 50 | H_maleate | 6.01 | +8.8 | 7 | -0.044 |  |
| 2026-cerka-d2o | 310 | 0.18 | 51 | H_maleate | 5.88 | +11.6 | 9 | -0.059 |  |
| 2026-cerka-d2o | 310 | 0.18 | 53 | H_maleate | 5.53 | +6.3 | 5 | -0.042 |  |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_maleate | 6.54 | -6.8 | 5 | +0.050 | TFP, cacodylate, imidazole |
| 2026-cerka-d2o | 310 | 0.33 | 83 | H_maleate | 5.84 | +10.5 | 8 | -0.054 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_maleate | 6.62 | +18.0 | 14 | -0.138 | BTP, TFP, cacodylate, imidazole, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 49 | H_maleate | 6.29 | +6.8 | 5 | -0.036 |  |
| 2026-cerka-d2o | 323 | 0.18 | 50 | H_maleate | 5.97 | +8.7 | 7 | -0.043 |  |
| 2026-cerka-d2o | 323 | 0.18 | 51 | H_maleate | 5.85 | +11.9 | 10 | -0.061 | BTP |
| 2026-cerka-d2o | 323 | 0.33 | 83 | H_maleate | 5.80 | +9.4 | 8 | -0.049 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_maleate", samples = [48, 49], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_maleate", samples = [48, 49], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_maleate", samples = [48, 49], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "H_maleate", samples = [47, 48, 49], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "H_maleate", samples = [80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_maleate", samples = [50, 51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_maleate", samples = [83], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_maleate", samples = [50, 51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_maleate", samples = [83], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_maleate", samples = [49, 50, 51, 53], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_maleate", samples = [80, 83], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_maleate", samples = [47, 49, 50, 51], reason = "..." },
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
| 2026-cerka-d2o | 283 | 0.33 | 77 | H_metimid_CH3 | 7.31 | -6.1 | 6 | +0.307 | phosphate |
| 2026-cerka-d2o | 310 | 0.03 | 7 | H_metimid_CH3 | 8.53 | +8.3 | 8 | -0.093 |  |
| 2026-cerka-d2o | 310 | 0.18 | 44 | H_metimid_CH3 | 7.52 | -13.7 | 14 | +0.119 | phosphate |
| 2026-cerka-d2o | 323 | 0.03 | 26 | H_metimid_CH3 | 4.17 | -12.0 | 12 |  | bAla |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_metimid_CH3", samples = [77], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_metimid_CH3", samples = [7], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_metimid_CH3", samples = [44], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_metimid_CH3", samples = [26], reason = "..." },
```

</details>

### Phosphate (phosphate)

![phosphate](plots/phosphate.png)
![pKa-phosphate](plots/pKa-phosphate.png)
![shifts-phosphate](plots/shifts-phosphate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 44 | P_phosphate | 7.32 | +103.6 | 7 | +0.077 |  |
| 2025-mitala-d2o | 283 | 0.18 | 45 | P_phosphate | 7.15 | +118.8 | 8 | +0.083 | cacodylate, imidazole |
| 2025-mitala-d2o | 283 | 0.18 | 46 | P_phosphate | 6.89 | +135.0 | 9 | +0.097 | TFP, cacodylate, imidazole |
| 2025-mitala-d2o | 283 | 0.33 | 74 | P_phosphate | 7.45 | +79.3 | 5 | +0.068 |  |
| 2025-mitala-d2o | 283 | 0.33 | 75 | P_phosphate | 7.22 | +81.9 | 5 | +0.058 |  |
| 2025-mitala-d2o | 298 | 0.18 | 44 | P_phosphate | 7.23 | +82.5 | 5 | +0.058 | TFP |
| 2025-mitala-d2o | 298 | 0.18 | 45 | P_phosphate | 7.06 | +93.3 | 6 | +0.062 | TFP |
| 2025-mitala-d2o | 298 | 0.18 | 46 | P_phosphate | 6.83 | +93.7 | 6 | +0.064 | TFP, cacodylate, imidazole |
| 2025-mitala-d2o | 310 | 0.18 | 45 | P_phosphate | 7.01 | +82.8 | 5 | +0.053 | TFP |
| 2025-mitala-d2o | 320 | 0.18 | 43 | P_phosphate | 7.42 | +79.2 | 5 | +0.064 |  |
| 2025-mitala-d2o | 320 | 0.18 | 44 | P_phosphate | 7.13 | +101.7 | 7 | +0.066 |  |
| 2025-mitala-d2o | 320 | 0.18 | 45 | P_phosphate | 6.98 | +106.1 | 7 | +0.066 |  |
| 2025-mitala-d2o | 320 | 0.18 | 46 | P_phosphate | 6.74 | +103.0 | 7 | +0.067 | cacodylate |
| 2025-mitala-d2o | 320 | 0.18 | 47 | P_phosphate | 6.49 | +84.2 | 5 | +0.068 | cacodylate, maleate |
| 2025-mitala-d2o | 320 | 0.33 | 74 | P_phosphate | 7.25 | +78.4 | 5 | +0.056 |  |
| 2025-mitala-d2o | 320 | 0.33 | 75 | P_phosphate | 7.03 | +84.1 | 5 | +0.053 |  |
| 2026-cerka-d2o | 283 | 0.18 | 46 | P_phosphate | 7.00 | -83.1 | 6 | -0.058 |  |
| 2026-cerka-d2o | 283 | 0.18 | 47 | P_phosphate | 6.69 | -69.3 | 5 | -0.058 | BTP |
| 2026-cerka-d2o | 283 | 0.33 | 76 | P_phosphate | 7.62 | -74.1 | 6 | -0.078 | TFP |
| 2026-cerka-d2o | 283 | 0.33 | 77 | P_phosphate | 7.31 | -86.6 | 7 | -0.065 | metimid |
| 2026-cerka-d2o | 298 | 0.18 | 45 | P_phosphate | 7.25 | -74.5 | 6 | -0.053 |  |
| 2026-cerka-d2o | 298 | 0.18 | 46 | P_phosphate | 6.91 | -90.7 | 7 | -0.060 |  |
| 2026-cerka-d2o | 298 | 0.18 | 47 | P_phosphate | 6.60 | -75.4 | 6 | -0.061 |  |
| 2026-cerka-d2o | 298 | 0.33 | 76 | P_phosphate | 7.53 | -85.3 | 6 | -0.084 |  |
| 2026-cerka-d2o | 298 | 0.33 | 77 | P_phosphate | 7.22 | -100.1 | 8 | -0.072 |  |
| 2026-cerka-d2o | 298 | 0.33 | 78 | P_phosphate | 6.88 | -80.9 | 6 | -0.053 | BTP |
| 2026-cerka-d2o | 298 | 0.33 | 79 | P_phosphate | 6.58 | -66.9 | 5 | -0.052 |  |
| 2026-cerka-d2o | 310 | 0.18 | 44 | P_phosphate | 7.52 | -70.4 | 5 | -0.066 | metimid |
| 2026-cerka-d2o | 310 | 0.18 | 45 | P_phosphate | 7.21 | -78.3 | 6 | -0.054 |  |
| 2026-cerka-d2o | 310 | 0.18 | 46 | P_phosphate | 6.88 | -94.7 | 7 | -0.061 |  |
| 2026-cerka-d2o | 310 | 0.18 | 47 | P_phosphate | 6.57 | -80.1 | 6 | -0.062 |  |
| 2026-cerka-d2o | 310 | 0.18 | 48 | P_phosphate | 6.64 | -71.6 | 5 | -0.052 |  |
| 2026-cerka-d2o | 310 | 0.33 | 76 | P_phosphate | 7.50 | -88.7 | 7 | -0.086 |  |
| 2026-cerka-d2o | 310 | 0.33 | 77 | P_phosphate | 7.18 | -94.9 | 7 | -0.066 | BTP |
| 2026-cerka-d2o | 310 | 0.33 | 78 | P_phosphate | 6.84 | -74.1 | 6 | -0.047 |  |
| 2026-cerka-d2o | 310 | 0.33 | 79 | P_phosphate | 6.54 | -68.4 | 5 | -0.051 |  |
| 2026-cerka-d2o | 323 | 0.18 | 45 | P_phosphate | 7.19 | -67.8 | 5 | -0.045 | TFP |
| 2026-cerka-d2o | 323 | 0.18 | 46 | P_phosphate | 6.86 | -79.6 | 6 | -0.049 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | P_phosphate | 6.62 | -167.9 | 13 | -0.118 | BTP, TFP, cacodylate, imidazole, maleate |
| 2026-cerka-d2o | 323 | 0.33 | 76 | P_phosphate | 7.47 | -84.7 | 6 | -0.077 |  |
| 2026-cerka-d2o | 323 | 0.33 | 77 | P_phosphate | 7.15 | -90.1 | 7 | -0.060 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "P_phosphate", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "P_phosphate", samples = [74, 75], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "P_phosphate", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "P_phosphate", samples = [45], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "P_phosphate", samples = [43, 44, 45, 46, 47], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "P_phosphate", samples = [74, 75], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "P_phosphate", samples = [46, 47], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "P_phosphate", samples = [76, 77], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "P_phosphate", samples = [45, 46, 47], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "P_phosphate", samples = [76, 77, 78, 79], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "P_phosphate", samples = [44, 45, 46, 47, 48], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "P_phosphate", samples = [76, 77, 78, 79], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "P_phosphate", samples = [45, 46, 47], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.33 M
  { label = "P_phosphate", samples = [76, 77], reason = "..." },
```

</details>

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 298 | 0.33 | 78 | H_piperazine | 6.49 | +12.0 | 5 | -0.049 |  |
| 2025-mitala-d2o | 298 | 0.33 | 79 | H_piperazine | 6.25 | +14.6 | 6 | -0.053 |  |
| 2025-mitala-d2o | 298 | 0.33 | 80 | H_piperazine | 5.99 | +12.8 | 5 | -0.048 |  |
| 2025-mitala-d2o | 310 | 0.33 | 79 | H_piperazine | 6.20 | +13.9 | 6 | -0.054 |  |
| 2025-mitala-d2o | 310 | 0.33 | 80 | H_piperazine | 5.93 | +13.6 | 6 | -0.048 |  |
| 2025-mitala-d2o | 320 | 0.33 | 79 | H_piperazine | 6.16 | +13.4 | 6 | -0.059 | imidazole |
| 2025-mitala-d2o | 320 | 0.33 | 80 | H_piperazine | 5.88 | +12.3 | 5 | -0.045 | maleate |
| 2026-cerka-d2o | 283 | 0.18 | 51 | H_piperazine | 6.01 | -12.2 | 5 | +0.051 | maleate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_piperazine", samples = [78, 79, 80], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_piperazine", samples = [79, 80], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "H_piperazine", samples = [79, 80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_piperazine", samples = [51], reason = "..." },
```

</details>

### Succinate (succinate)

![succinate](plots/succinate.png)
![pKa-succinate](plots/pKa-succinate.png)
![shifts-succinate](plots/shifts-succinate.png)

No possible outliers.

### 2,4,6-Trifluorophenol (TFP)

![TFP](plots/TFP.png)
![pKa-TFP](plots/pKa-TFP.png)
![shifts-TFP](plots/shifts-TFP.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 17 | F_TFP_para | 6.71 | +100.0 | 5 | -0.037 |  |
| 2025-mitala-d2o | 283 | 0.18 | 46 | F_TFP_para | 6.89 | -120.4 | 6 | +0.033 | cacodylate, imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.33 | 77 | F_TFP_para | 6.85 | +133.0 | 7 | -0.041 |  |
| 2025-mitala-d2o | 298 | 0.18 | 44 | F_TFP_para | 7.23 | -192.8 | 10 | +0.033 | phosphate |
| 2025-mitala-d2o | 298 | 0.18 | 45 | F_TFP_para | 7.06 | -191.9 | 10 | +0.036 | phosphate |
| 2025-mitala-d2o | 298 | 0.18 | 46 | F_TFP_para | 6.83 | -157.9 | 8 | +0.039 | cacodylate, imidazole, phosphate |
| 2025-mitala-d2o | 298 | 0.33 | 71 | F_TFP_para | 8.00 | -134.2 | 7 | +0.035 |  |
| 2025-mitala-d2o | 298 | 0.33 | 72 | F_TFP_para | 7.83 | -144.2 | 7 | +0.030 |  |
| 2025-mitala-d2o | 310 | 0.18 | 45 | F_TFP_para | 7.01 | -169.3 | 9 | +0.030 | phosphate |
| 2026-cerka-d2o | 283 | 0.18 | 44 | F_TFP_ortho | 7.65 | +69.5 | 5 | -0.057 | BTP |
| 2026-cerka-d2o | 283 | 0.33 | 76 | F_TFP_ortho | 7.62 | +67.8 | 5 | -0.054 | phosphate |
| 2026-cerka-d2o | 298 | 0.03 | 15 | H_TFP | 6.66 | -10.6 | 6 | +0.194 |  |
| 2026-cerka-d2o | 298 | 0.18 | 49 | F_TFP_para | 6.36 | +81.5 | 5 | -0.043 | BTP |
| 2026-cerka-d2o | 310 | 0.18 | 37 | F_TFP_para | 8.92 | +86.2 | 6 |  |  |
| 2026-cerka-d2o | 310 | 0.33 | 75 | H_TFP | 7.80 | -10.4 | 6 | +0.137 |  |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_TFP | 6.54 | +10.6 | 6 | -0.205 | cacodylate, imidazole, maleate |
| 2026-cerka-d2o | 323 | 0.03 | 16 | H_TFP | 6.66 | +12.6 | 7 | -0.163 |  |
| 2026-cerka-d2o | 323 | 0.18 | 45 | F_TFP_ortho | 7.19 | +74.0 | 6 | -0.053 | phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 47 | F_TFP_ortho | 6.62 | +111.3 | 9 | -0.113 | BTP, cacodylate, imidazole, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 48 | H_TFP | 6.61 | +13.9 | 8 | -0.190 |  |
| 2026-cerka-d2o | 323 | 0.33 | 79 | H_TFP | 6.51 | -13.0 | 8 | +0.214 | bAla |
| 2026-cerka-d2o | 323 | 0.33 | 81 | H_TFP | 6.23 | -13.3 | 8 | +0.350 | BTP |
| 2026-cerka-d2o | 323 | 0.33 | 89 | H_TFP | 5.22 | +9.9 | 6 |  |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "F_TFP_para", samples = [17], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_TFP_para", samples = [46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_TFP_para", samples = [77], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "F_TFP_para", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "F_TFP_para", samples = [71, 72], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "F_TFP_para", samples = [45], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_TFP_ortho", samples = [44], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_TFP_ortho", samples = [76], reason = "..." },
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

No possible outliers.

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
