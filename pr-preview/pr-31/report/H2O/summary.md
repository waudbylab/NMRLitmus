# Calibration: H2O

This calibration combines 2 datasets. Each is also fitted on its own ([2025-mitala-h2o](2025-mitala-h2o/index.html), [2026-h2o](2026-h2o/index.html)), and the fits are compared in [comparison](comparison/index.html).

Anchor: phosphate pKa 2 (source: PLACEHOLDER (computed, not a literature table)).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-h2o 283 K 0.03 M | 428 | 1 | 0.009 |
| 2025-mitala-h2o 298 K 0.03 M | 427 | 0 | 0.006 |
| 2025-mitala-h2o 310 K 0.03 M | 427 | 0 | 0.007 |
| 2025-mitala-h2o 283 K 0.18 M | 429 | 2 | 0.011 |
| 2025-mitala-h2o 298 K 0.18 M | 430 | 0 | 0.012 |
| 2025-mitala-h2o 310 K 0.18 M | 425 | 1 | 0.010 |
| 2025-mitala-h2o 283 K 0.33 M | 427 | 6 | 0.012 |
| 2025-mitala-h2o 298 K 0.33 M | 424 | 12 | 0.014 |
| 2025-mitala-h2o 310 K 0.33 M | 424 | 11 | 0.018 |
| 2026-h2o 298 K 0.03 M | 796 | 27 | 0.014 |
| 2026-h2o 283 K 0.03 M | 793 | 22 | 0.018 |
| 2026-h2o 310 K 0.03 M | 798 | 18 | 0.012 |
| 2026-h2o 323 K 0.03 M | 798 | 22 | 0.016 |
| 2026-h2o 298 K 0.18 M | 794 | 13 | 0.019 |
| 2026-h2o 283 K 0.18 M | 794 | 46 | 0.024 |
| 2026-h2o 310 K 0.18 M | 797 | 7 | 0.017 |
| 2026-h2o 323 K 0.18 M | 799 | 7 | 0.016 |
| 2026-h2o 298 K 0.33 M | 796 | 10 | 0.011 |
| 2026-h2o 283 K 0.33 M | 797 | 11 | 0.018 |
| 2026-h2o 310 K 0.33 M | 798 | 5 | 0.011 |
| 2026-h2o 323 K 0.33 M | 799 | 35 | 0.021 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-h2o](plots/pH-2025-mitala-h2o.png)
![pH-2026-h2o](plots/pH-2026-h2o.png)

## Warnings

- bAla pKa 1: dCp fitted -1.41 kJ/mol/K, far from its prior 0 ± 0.3; usually a sign that something else in the data is wrong.
- glycine pKa 1: dCp fitted -0.91 kJ/mol/K, far from its prior 0 ± 0.3; usually a sign that something else in the data is wrong.
- phosphate pKa 1: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).
- phosphate pKa 3: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | block gap | |
|---|---|---|---|---|---|---|---|
| acetate | 1 | 4.779 ± 0.0038 | 0.4661 ± 0.27 | -0.324 ± 0.026 | 0.4531 ± 0.016 | 0.075 |  |
| bAla | 1 | 3.473 ± 0.0054 | 8.115 ± 0.36 | -1.415 ± 0.035 | 0.8238 ± 0.022 | 0.186 |  |
| bAla | 2 | 10.19 ± 0.011 | 46.82 ± 0.47 | -0.2226 ± 0.027 | 0.3088 ± 0.035 | 0.671 |  |
| BTP | 1 | 6.754 ± 0.003 | 47.67 ± 0.2 | 0.4951 ± 0.016 | 0.1814 ± 0.013 | 0.111 |  |
| BTP | 2 | 9.017 ± 0.0041 | 43.15 ± 0.28 | -0.1065 ± 0.02 | 0.2398 ± 0.017 | 0.265 |  |
| cacodylate | 1 | 1.859 ± 0.021 | 0.2909 ± 1.3 | -0.7081 ± 0.052 | 0.552 ± 0.081 |  |  |
| cacodylate | 2 | 6.284 ± 0.0026 | -1.805 ± 0.18 | -0.02615 ± 0.016 | 0.3695 ± 0.011 | 0.036 |  |
| chloroacetate | 1 | 2.862 ± 0.0071 | -1.993 ± 0.47 | -0.7898 ± 0.043 | 0.6721 ± 0.029 | 0.162 |  |
| cyanoacetate | 1 | 2.526 ± 0.0088 | -0.3419 ± 0.59 | -0.7966 ± 0.043 | 0.6913 ± 0.037 | 0.181 |  |
| DFHBA | 1 | 2.897 ± 0.0092 | -6.477 ± 0.62 | -0.5742 ± 0.059 | 0.6562 ± 0.038 | 0.153 |  |
| DFHBA | 2 | 8.353 ± 0.0028 | 15.33 ± 0.19 | -0.0276 ± 0.017 | 0.5462 ± 0.012 | 0.070 |  |
| formate | 1 | 3.731 ± 0.005 | 1.725 ± 0.34 | -0.8222 ± 0.032 | 0.5414 ± 0.021 | 0.128 |  |
| glycine | 1 | 2.383 ± 0.0086 | 7.243 ± 0.58 | -0.9099 ± 0.044 | 0.6225 ± 0.035 | 0.217 |  |
| glycine | 2 | 9.513 ± 0.005 | 43.64 ± 0.31 | -0.1572 ± 0.023 | 1.339 ± 0.021 | 0.203 |  |
| HEPES | 1 | 2.905 ± 0.022 | 14.46 ± 1.8 |  | 0.7336 ± 0.072 | 0.337 |  |
| HEPES | 2 | 7.568 ± 0.0024 | 20.77 ± 0.19 |  | 0.6526 ± 0.011 | 0.063 |  |
| imidazole | 1 | 7.014 ± 0.0023 | 37.43 ± 0.16 | 0.1197 ± 0.013 | 0.4477 ± 0.01 | 0.067 |  |
| maleate | 1 | 2.163 ± 0.022 | 1.724 ± 1.6 | -0.2857 ± 0.097 | 0.5516 ± 0.099 |  |  |
| maleate | 2 | 6.303 ± 0.0027 | -3.533 ± 0.19 | -0.1911 ± 0.016 | 0.1179 ± 0.011 | 0.020 |  |
| metimid | 1 | 7.914 ± 0.0028 | 41.18 ± 0.19 | 0.1043 ± 0.017 | 0.4773 ± 0.012 | 0.057 |  |
| phosphate | 1 | 2.216 ± 0.039 | -10.13 ± 2.7 | -0.02993 ± 0.098 | 0.06674 ± 0.095 | 0.225 | set by prior: pKa0, dH, dCp, b |
| phosphate | 2 | anchor | | | | | |
| phosphate | 3 | 12.23 ± 0.049 | 15.15 ± 2.8 | -0.003316 ± 0.096 | -0.1432 ± 0.095 | 0.320 | set by prior: pKa0, dH, dCp, b |
| piperazine | 1 | 5.413 ± 0.0027 | 33.52 ± 0.18 | 0.1368 ± 0.016 | 0.5107 ± 0.011 | 0.077 |  |
| piperazine | 2 | 9.728 ± 0.0076 | 45.88 ± 0.38 | -0.1777 ± 0.025 | 0.3841 ± 0.027 | 0.319 |  |
| succinate | 1 | 4.186 ± 0.013 | 4.984 ± 0.86 | -0.566 ± 0.05 | 0.6247 ± 0.06 | 0.206 |  |
| succinate | 2 | 5.668 ± 0.0098 | 1.044 ± 0.72 | -0.1056 ± 0.034 | 0.4795 ± 0.049 | 0.156 |  |
| TFP | 1 | 7.246 ± 0.0029 | 12.73 ± 0.2 | 0.1688 ± 0.019 | 0.3287 ± 0.012 | 0.052 |  |
| Tris | 1 | 8.109 ± 0.0031 | 48.31 ± 0.21 | -0.04699 ± 0.019 | 0.4105 ± 0.013 | 0.063 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals. Block gap: the largest difference (pH units) between the joint fit and a block fitted on its own, over the blocks that determine the site to better than 0.05.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.03 | 16 | H_acetate | 4.99 | -7.4 | 7 | +0.082 |  |
| 2025-mitala-h2o | 310 | 0.18 | 46 | H_acetate | 5.36 | -14.1 | 14 | +0.213 |  |
| 2026-h2o | 283 | 0.18 | 54 | H_acetate | 5.24 | +9.7 | 10 | -0.131 | BTP, bAla |
| 2026-h2o | 298 | 0.03 | 26 | H_acetate | 3.97 | +5.2 | 5 | -0.101 | DFHBA, bAla, chloroacetate, formate, succinate |
| 2026-h2o | 323 | 0.33 | 87 | H_acetate | 5.09 | +13.7 | 14 | -0.135 | BTP, bAla, cacodylate, maleate, piperazine, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_acetate", samples = [16], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_acetate", samples = [46], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_acetate", samples = [54], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_acetate", samples = [26], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_acetate", samples = [87], reason = "..." },
```

</details>

### β-Alanine (bAla)

![bAla](plots/bAla.png)
![pKa-bAla](plots/pKa-bAla.png)
![shifts-bAla](plots/shifts-bAla.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | H_bAla_CH2COO | 9.70 | +14.0 | 10 | -0.344 | BTP, DFHBA, TFP, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.18 | 56 | H_bAla_CH2COO | 4.53 | -11.3 | 8 | +0.124 | BTP, metimid, succinate |
| 2026-h2o | 283 | 0.18 | 57 | H_bAla_CH2COO | 4.38 | -13.0 | 9 | +0.119 | BTP, succinate |
| 2026-h2o | 283 | 0.18 | 58 | H_bAla_CH2COO | 3.89 | -12.1 | 9 | +0.084 | BTP |
| 2026-h2o | 283 | 0.18 | 59 | H_bAla_CH2COO | 3.47 | -13.9 | 10 | +0.126 | formate, glycine |
| 2026-h2o | 283 | 0.18 | 48 | H_bAla_CH2N | 6.76 | +59.6 | 7 |  | BTP, TFP, phosphate |
| 2026-h2o | 283 | 0.18 | 49 | H_bAla_CH2N | 6.49 | +74.3 | 9 |  | BTP, TFP, maleate, phosphate |
| 2026-h2o | 283 | 0.18 | 50 | H_bAla_CH2N | 6.16 | +86.1 | 10 |  | BTP |
| 2026-h2o | 283 | 0.18 | 51 | H_bAla_CH2N | 5.92 | +87.9 | 10 |  | BTP, maleate |
| 2026-h2o | 283 | 0.18 | 52 | H_bAla_CH2N | 5.62 | +89.7 | 11 |  | BTP, maleate |
| 2026-h2o | 283 | 0.18 | 53 | H_bAla_CH2N | 5.44 | +89.9 | 11 |  | BTP |
| 2026-h2o | 283 | 0.18 | 54 | H_bAla_CH2N | 5.24 | +89.1 | 11 |  | BTP, acetate |
| 2026-h2o | 283 | 0.18 | 55 | H_bAla_CH2N | 4.91 | +85.6 | 10 | -4.827 | BTP |
| 2026-h2o | 283 | 0.18 | 56 | H_bAla_CH2N | 4.53 | +76.1 | 9 | -2.260 | BTP, metimid, succinate |
| 2026-h2o | 283 | 0.18 | 57 | H_bAla_CH2N | 4.38 | +70.9 | 8 | -1.758 | BTP, succinate |
| 2026-h2o | 283 | 0.18 | 58 | H_bAla_CH2N | 3.89 | +46.6 | 6 | -0.882 | BTP |
| 2026-h2o | 298 | 0.03 | 2 | H_bAla_CH2COO | 9.21 | +11.0 | 8 | -0.279 | BTP, DFHBA, TFP, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 26 | H_bAla_CH2COO | 3.97 | -27.9 | 20 | +0.232 | DFHBA, acetate, chloroacetate, formate, succinate |
| 2026-h2o | 298 | 0.18 | 57 | H_bAla_CH2COO | 4.39 | +15.0 | 11 | -0.169 | succinate |
| 2026-h2o | 323 | 0.03 | 2 | H_bAla_CH2COO | 8.66 | +7.3 | 5 | -0.163 | BTP, DFHBA, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.18 | 37 | H_bAla_CH2COO | 8.76 | -7.4 | 5 | +0.138 | glycine |
| 2026-h2o | 323 | 0.18 | 38 | H_bAla_CH2COO | 8.56 | -7.7 | 5 | +0.203 |  |
| 2026-h2o | 323 | 0.33 | 88 | H_bAla_CH2COO | 4.16 | -17.4 | 12 | +0.116 | BTP |
| 2026-h2o | 323 | 0.33 | 89 | H_bAla_CH2COO | 4.51 | -16.5 | 12 | +0.146 | BTP |
| 2026-h2o | 323 | 0.33 | 90 | H_bAla_CH2COO | 4.07 | -16.3 | 11 | +0.106 | BTP |
| 2026-h2o | 323 | 0.33 | 91 | H_bAla_CH2COO | 3.69 | -11.1 | 8 | +0.082 |  |
| 2026-h2o | 323 | 0.33 | 83 | H_bAla_CH2N | 5.80 | +67.1 | 8 |  | BTP, maleate |
| 2026-h2o | 323 | 0.33 | 84 | H_bAla_CH2N | 5.51 | +81.0 | 10 |  | BTP |
| 2026-h2o | 323 | 0.33 | 85 | H_bAla_CH2N | 5.35 | +85.3 | 10 |  | BTP |
| 2026-h2o | 323 | 0.33 | 86 | H_bAla_CH2N | 5.22 | +86.6 | 10 |  | BTP |
| 2026-h2o | 323 | 0.33 | 87 | H_bAla_CH2N | 5.09 | +89.4 | 11 |  | BTP, acetate, cacodylate, maleate, piperazine, succinate |
| 2026-h2o | 323 | 0.33 | 88 | H_bAla_CH2N | 4.16 | +59.3 | 7 | -1.040 | BTP |
| 2026-h2o | 323 | 0.33 | 89 | H_bAla_CH2N | 4.51 | +74.9 | 9 | -1.744 | BTP |
| 2026-h2o | 323 | 0.33 | 90 | H_bAla_CH2N | 4.07 | +54.4 | 6 | -0.928 | BTP |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_bAla_CH2COO", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_bAla_CH2COO", samples = [56, 57, 58, 59], reason = "..." },
  { label = "H_bAla_CH2N", samples = [48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_bAla_CH2COO", samples = [2, 26], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_bAla_CH2COO", samples = [57], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_bAla_CH2COO", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_bAla_CH2COO", samples = [37, 38], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_bAla_CH2COO", samples = [88, 89, 90, 91], reason = "..." },
  { label = "H_bAla_CH2N", samples = [83, 84, 85, 86, 87, 88, 89, 90], reason = "..." },
```

</details>

### Bis-tris propane (BTP)

![BTP](plots/BTP.png)
![pKa-BTP](plots/pKa-BTP.png)
![shifts-BTP](plots/shifts-BTP.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | H_BTP_CH2OH | 9.70 | +32.5 | 32 | -0.584 | DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 2 | H_BTP_CH2central | 9.70 | -31.9 | 17 | +0.221 | DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 8 | H_BTP_CH2central | 8.70 | -14.3 | 7 | +0.144 | metimid |
| 2026-h2o | 283 | 0.03 | 13 | H_BTP_CH2central | 7.67 | +11.9 | 6 | -0.074 |  |
| 2026-h2o | 283 | 0.03 | 14 | H_BTP_CH2central | 7.41 | +12.0 | 6 | -0.068 |  |
| 2026-h2o | 283 | 0.03 | 15 | H_BTP_CH2central | 7.16 | -15.7 | 8 | +0.096 |  |
| 2026-h2o | 283 | 0.18 | 47 | H_BTP_CH2N | 7.05 | -45.3 | 7 | +0.470 | TFP, phosphate |
| 2026-h2o | 283 | 0.18 | 48 | H_BTP_CH2N | 6.76 | -58.2 | 9 | +0.927 | TFP, bAla, phosphate |
| 2026-h2o | 283 | 0.18 | 49 | H_BTP_CH2N | 6.49 | -71.6 | 10 | +1.892 | TFP, bAla, maleate, phosphate |
| 2026-h2o | 283 | 0.18 | 50 | H_BTP_CH2N | 6.16 | -79.6 | 12 |  | bAla |
| 2026-h2o | 283 | 0.18 | 51 | H_BTP_CH2N | 5.92 | -83.6 | 12 |  | bAla, maleate |
| 2026-h2o | 283 | 0.18 | 52 | H_BTP_CH2N | 5.62 | -85.3 | 12 |  | bAla, maleate |
| 2026-h2o | 283 | 0.18 | 53 | H_BTP_CH2N | 5.44 | -86.1 | 13 |  | bAla |
| 2026-h2o | 283 | 0.18 | 54 | H_BTP_CH2N | 5.24 | -85.8 | 13 |  | acetate, bAla |
| 2026-h2o | 283 | 0.18 | 55 | H_BTP_CH2N | 4.91 | -83.5 | 12 |  | bAla |
| 2026-h2o | 283 | 0.18 | 56 | H_BTP_CH2N | 4.53 | -76.4 | 11 |  | bAla, metimid, succinate |
| 2026-h2o | 283 | 0.18 | 57 | H_BTP_CH2N | 4.38 | -71.2 | 10 |  | bAla, succinate |
| 2026-h2o | 283 | 0.18 | 58 | H_BTP_CH2N | 3.89 | -45.2 | 7 |  | bAla |
| 2026-h2o | 298 | 0.03 | 2 | H_BTP_CH2OH | 9.21 | +20.6 | 21 | -0.353 | DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 2 | H_BTP_CH2central | 9.21 | +53.8 | 28 | -0.356 | DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 6 | H_BTP_CH2central | 9.00 | -11.8 | 6 | +0.076 | glycine |
| 2026-h2o | 298 | 0.18 | 49 | H_BTP_CH2OH | 6.40 | -14.0 | 14 | +0.438 | phosphate |
| 2026-h2o | 310 | 0.03 | 2 | H_BTP_CH2N | 8.83 | +46.9 | 7 | -0.198 | DFHBA, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_BTP_CH2OH | 8.83 | +11.6 | 12 | -0.193 | DFHBA, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_BTP_CH2central | 8.83 | +29.1 | 15 | -0.187 | DFHBA, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_BTP_CH2N | 8.66 | +43.2 | 6 | -0.184 | DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_BTP_CH2OH | 8.66 | +10.0 | 10 | -0.170 | DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_BTP_CH2central | 8.66 | +27.0 | 14 | -0.178 | DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 14 | H_BTP_CH2central | 7.31 | -14.3 | 7 | +0.162 |  |
| 2026-h2o | 323 | 0.33 | 82 | H_BTP_CH2N | 6.07 | -39.0 | 6 | +0.385 | TFP, cacodylate, maleate, phosphate |
| 2026-h2o | 323 | 0.33 | 83 | H_BTP_CH2N | 5.80 | -60.7 | 9 | +0.861 | bAla, maleate |
| 2026-h2o | 323 | 0.33 | 84 | H_BTP_CH2N | 5.51 | -75.7 | 11 | +1.789 | bAla |
| 2026-h2o | 323 | 0.33 | 85 | H_BTP_CH2N | 5.35 | -80.6 | 12 | +2.606 | bAla |
| 2026-h2o | 323 | 0.33 | 86 | H_BTP_CH2N | 5.22 | -83.2 | 12 |  | bAla |
| 2026-h2o | 323 | 0.33 | 87 | H_BTP_CH2N | 5.09 | -72.3 | 11 |  | acetate, bAla, cacodylate, maleate, piperazine, succinate |
| 2026-h2o | 323 | 0.33 | 88 | H_BTP_CH2N | 4.16 | -60.8 | 9 |  | bAla |
| 2026-h2o | 323 | 0.33 | 89 | H_BTP_CH2N | 4.51 | -77.3 | 11 |  | bAla |
| 2026-h2o | 323 | 0.33 | 90 | H_BTP_CH2N | 4.07 | -55.1 | 8 |  | bAla |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_BTP_CH2OH", samples = [2], reason = "..." },
  { label = "H_BTP_CH2central", samples = [2, 8, 13, 14, 15], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_BTP_CH2N", samples = [47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_BTP_CH2OH", samples = [2], reason = "..." },
  { label = "H_BTP_CH2central", samples = [2, 6], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_BTP_CH2OH", samples = [49], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_BTP_CH2N", samples = [2], reason = "..." },
  { label = "H_BTP_CH2OH", samples = [2], reason = "..." },
  { label = "H_BTP_CH2central", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_BTP_CH2N", samples = [2], reason = "..." },
  { label = "H_BTP_CH2OH", samples = [2], reason = "..." },
  { label = "H_BTP_CH2central", samples = [2, 14], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_BTP_CH2N", samples = [82, 83, 84, 85, 86, 87, 88, 89, 90], reason = "..." },
```

</details>

### Cacodylate (cacodylate)

![cacodylate](plots/cacodylate.png)
![pKa-cacodylate](plots/pKa-cacodylate.png)
![shifts-cacodylate](plots/shifts-cacodylate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_cacodylate | 5.24 | +6.9 | 6 | -0.090 | piperazine |
| 2026-h2o | 323 | 0.33 | 82 | H_cacodylate | 6.07 | +6.2 | 6 | -0.030 | BTP, TFP, maleate, phosphate |
| 2026-h2o | 323 | 0.33 | 87 | H_cacodylate | 5.09 | +5.9 | 6 | -0.119 | BTP, acetate, bAla, maleate, piperazine, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_cacodylate", samples = [48], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_cacodylate", samples = [82, 87], reason = "..." },
```

</details>

### Chloroacetate (chloroacetate)

![chloroacetate](plots/chloroacetate.png)
![pKa-chloroacetate](plots/pKa-chloroacetate.png)
![shifts-chloroacetate](plots/shifts-chloroacetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 298 | 0.03 | 26 | H_chloroacetate | 3.97 | +5.4 | 5 | -0.185 | DFHBA, acetate, bAla, formate, succinate |
| 2026-h2o | 323 | 0.03 | 6 | H_chloroacetate | 8.63 | -5.9 | 6 |  | glycine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_chloroacetate", samples = [26], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_chloroacetate", samples = [6], reason = "..." },
```

</details>

### Cyanoacetate (cyanoacetate)

![cyanoacetate](plots/cyanoacetate.png)
![pKa-cyanoacetate](plots/pKa-cyanoacetate.png)
![shifts-cyanoacetate](plots/shifts-cyanoacetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 298 | 0.33 | 82 | H_cyanoacetate | 6.11 | +5.2 | 5 |  | maleate, phosphate, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_cyanoacetate", samples = [82], reason = "..." },
```

</details>

### 2,6-Difluoro-4-hydroxybenzoate (DFHBA)

![DFHBA](plots/DFHBA.png)
![pKa-DFHBA](plots/pKa-DFHBA.png)
![shifts-DFHBA](plots/shifts-DFHBA.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | F_DFHBA | 9.70 | +158.0 | 9 |  | BTP, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 2 | H_DFHBA | 9.70 | +34.2 | 25 | -0.998 | BTP, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 6 | H_DFHBA | 9.15 | -20.4 | 15 | +0.204 | glycine |
| 2026-h2o | 298 | 0.03 | 2 | F_DFHBA | 9.21 | +145.2 | 8 | -0.452 | BTP, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 26 | F_DFHBA | 3.97 | +117.5 | 7 | -0.173 | acetate, bAla, chloroacetate, formate, succinate |
| 2026-h2o | 298 | 0.03 | 2 | H_DFHBA | 9.21 | +29.6 | 21 | -0.428 | BTP, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | F_DFHBA | 8.83 | +114.2 | 7 | -0.210 | BTP, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_DFHBA | 8.83 | +22.0 | 16 | -0.189 | BTP, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 310 | 0.18 | 38 | H_DFHBA | 8.71 | -8.9 | 6 | +0.072 |  |
| 2026-h2o | 323 | 0.03 | 2 | F_DFHBA | 8.66 | +122.6 | 7 | -0.198 | BTP, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_DFHBA | 8.66 | +21.7 | 16 | -0.167 | BTP, TFP, Tris, bAla, glycine, metimid, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "F_DFHBA", samples = [2], reason = "..." },
  { label = "H_DFHBA", samples = [2, 6], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "F_DFHBA", samples = [2, 26], reason = "..." },
  { label = "H_DFHBA", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "F_DFHBA", samples = [2], reason = "..." },
  { label = "H_DFHBA", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_DFHBA", samples = [38], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "F_DFHBA", samples = [2], reason = "..." },
  { label = "H_DFHBA", samples = [2], reason = "..." },
```

</details>

### Formate (formate)

![formate](plots/formate.png)
![pKa-formate](plots/pKa-formate.png)
![shifts-formate](plots/shifts-formate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.18 | 59 | H_formate | 3.47 | +5.2 | 5 | +0.048 | bAla, glycine |
| 2026-h2o | 283 | 0.33 | 88 | H_formate | 4.21 | -6.4 | 6 | -0.061 |  |
| 2026-h2o | 283 | 0.33 | 90 | H_formate | 4.10 | -6.3 | 6 | -0.055 |  |
| 2026-h2o | 283 | 0.33 | 91 | H_formate | 3.66 | -5.7 | 6 | -0.049 |  |
| 2026-h2o | 298 | 0.03 | 26 | H_formate | 3.97 | -14.8 | 15 | -0.135 | DFHBA, acetate, bAla, chloroacetate, succinate |
| 2026-h2o | 323 | 0.18 | 59 | H_formate | 3.64 | -5.4 | 5 | -0.047 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_formate", samples = [59], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_formate", samples = [88, 90, 91], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_formate", samples = [26], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_formate", samples = [59], reason = "..." },
```

</details>

### Glycine (glycine)

![glycine](plots/glycine.png)
![pKa-glycine](plots/pKa-glycine.png)
![shifts-glycine](plots/shifts-glycine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | H_glycine | 9.70 | -84.0 | 44 | +0.485 | BTP, DFHBA, TFP, Tris, bAla, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 3 | H_glycine | 10.04 | +18.2 | 10 | -0.102 |  |
| 2026-h2o | 283 | 0.03 | 4 | H_glycine | 9.55 | +13.6 | 7 | -0.087 |  |
| 2026-h2o | 283 | 0.03 | 5 | H_glycine | 9.47 | +20.8 | 11 | -0.144 |  |
| 2026-h2o | 283 | 0.03 | 6 | H_glycine | 9.15 | +12.0 | 6 | -0.128 | DFHBA |
| 2026-h2o | 283 | 0.18 | 35 | H_glycine | 9.92 | +11.7 | 6 | -0.061 |  |
| 2026-h2o | 283 | 0.18 | 36 | H_glycine | 9.59 | +12.7 | 7 | -0.085 |  |
| 2026-h2o | 283 | 0.18 | 59 | H_glycine | 3.47 | +22.4 | 12 | -0.254 | bAla, formate |
| 2026-h2o | 298 | 0.03 | 1 | H_glycine | 10.12 | +23.1 | 12 | -0.201 |  |
| 2026-h2o | 298 | 0.03 | 2 | H_glycine | 9.21 | -105.5 | 55 | +0.620 | BTP, DFHBA, TFP, Tris, bAla, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 3 | H_glycine | 9.77 | +13.0 | 7 | -0.077 |  |
| 2026-h2o | 298 | 0.03 | 4 | H_glycine | 9.41 | +20.1 | 10 | -0.108 |  |
| 2026-h2o | 298 | 0.03 | 5 | H_glycine | 9.24 | +21.0 | 11 | -0.121 |  |
| 2026-h2o | 298 | 0.03 | 6 | H_glycine | 9.00 | +20.9 | 11 | -0.150 | BTP |
| 2026-h2o | 298 | 0.03 | 7 | H_glycine | 8.79 | +15.2 | 8 | -0.145 |  |
| 2026-h2o | 298 | 0.03 | 8 | H_glycine | 8.58 | +10.7 | 6 | -0.144 |  |
| 2026-h2o | 298 | 0.18 | 36 | H_glycine | 9.37 | +11.1 | 6 | -0.061 |  |
| 2026-h2o | 298 | 0.18 | 37 | H_glycine | 9.17 | +10.8 | 6 | -0.071 |  |
| 2026-h2o | 310 | 0.03 | 2 | H_glycine | 8.83 | -143.7 | 75 | +0.896 | BTP, DFHBA, TFP, Tris, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 3 | H_glycine | 9.51 | +11.4 | 6 | -0.067 |  |
| 2026-h2o | 310 | 0.03 | 4 | H_glycine | 9.12 | +18.6 | 10 | -0.098 |  |
| 2026-h2o | 310 | 0.03 | 5 | H_glycine | 9.01 | +20.2 | 11 | -0.111 |  |
| 2026-h2o | 310 | 0.03 | 6 | H_glycine | 8.78 | +18.3 | 10 | -0.119 |  |
| 2026-h2o | 310 | 0.03 | 7 | H_glycine | 8.59 | +16.8 | 9 | -0.137 |  |
| 2026-h2o | 310 | 0.03 | 8 | H_glycine | 8.43 | +13.3 | 7 | -0.138 |  |
| 2026-h2o | 310 | 0.03 | 9 | H_glycine | 8.32 | +10.0 | 5 | -0.127 |  |
| 2026-h2o | 323 | 0.03 | 2 | H_glycine | 8.66 | -124.7 | 65 | +0.698 | BTP, DFHBA, TFP, Tris, bAla, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 3 | H_glycine | 9.29 | +10.0 | 5 | -0.062 |  |
| 2026-h2o | 323 | 0.03 | 4 | H_glycine | 8.90 | +17.9 | 9 | -0.092 |  |
| 2026-h2o | 323 | 0.03 | 5 | H_glycine | 8.83 | +19.2 | 10 | -0.100 |  |
| 2026-h2o | 323 | 0.03 | 6 | H_glycine | 8.63 | +19.9 | 10 | -0.114 | chloroacetate |
| 2026-h2o | 323 | 0.03 | 7 | H_glycine | 8.50 | +18.8 | 10 | -0.120 |  |
| 2026-h2o | 323 | 0.03 | 8 | H_glycine | 8.36 | +16.3 | 9 | -0.123 |  |
| 2026-h2o | 323 | 0.03 | 9 | H_glycine | 8.26 | +14.2 | 7 | -0.122 |  |
| 2026-h2o | 323 | 0.03 | 10 | H_glycine | 8.10 | +10.5 | 5 | -0.117 |  |
| 2026-h2o | 323 | 0.18 | 37 | H_glycine | 8.76 | +11.4 | 6 | -0.062 | bAla |
| 2026-h2o | 323 | 0.33 | 67 | H_glycine | 9.22 | -9.7 | 5 | +0.044 |  |
| 2026-h2o | 323 | 0.33 | 68 | H_glycine | 8.90 | +10.3 | 5 | -0.055 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_glycine", samples = [2, 3, 4, 5, 6], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_glycine", samples = [35, 36, 59], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_glycine", samples = [1, 2, 3, 4, 5, 6, 7, 8], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_glycine", samples = [36, 37], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_glycine", samples = [2, 3, 4, 5, 6, 7, 8, 9], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_glycine", samples = [2, 3, 4, 5, 6, 7, 8, 9, 10], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_glycine", samples = [37], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_glycine", samples = [67, 68], reason = "..." },
```

</details>

### HEPES (HEPES)

![HEPES](plots/HEPES.png)
![pKa-HEPES](plots/pKa-HEPES.png)
![shifts-HEPES](plots/shifts-HEPES.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.33 | 81 | H_HEPES_4 | 3.76 | -5.6 | 6 | +0.037 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_HEPES_4", samples = [81], reason = "..." },
```

</details>

### Imidazole (imidazole)

![imidazole](plots/imidazole.png)
![pKa-imidazole](plots/pKa-imidazole.png)
![shifts-imidazole](plots/shifts-imidazole.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | H_imidazole_H2 | 9.70 | +15.1 | 10 |  | BTP, DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 2 | H_imidazole_H4H5 | 9.70 | +6.1 | 6 |  | BTP, DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 2 | H_imidazole_H2 | 9.21 | +11.1 | 7 |  | BTP, DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 2 | H_imidazole_H4H5 | 9.21 | +5.5 | 6 |  | BTP, DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_imidazole_H2", samples = [2], reason = "..." },
  { label = "H_imidazole_H4H5", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_imidazole_H2", samples = [2], reason = "..." },
  { label = "H_imidazole_H4H5", samples = [2], reason = "..." },
```

</details>

### Maleate (maleate)

![maleate](plots/maleate.png)
![pKa-maleate](plots/pKa-maleate.png)
![shifts-maleate](plots/shifts-maleate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.33 | 71 | H_maleate | 6.21 | -7.9 | 6 | +0.046 |  |
| 2025-mitala-h2o | 283 | 0.33 | 72 | H_maleate | 5.96 | -8.0 | 6 | +0.041 |  |
| 2025-mitala-h2o | 298 | 0.33 | 71 | H_maleate | 6.13 | -8.3 | 6 | +0.044 |  |
| 2025-mitala-h2o | 298 | 0.33 | 72 | H_maleate | 5.88 | -8.7 | 6 | +0.044 |  |
| 2025-mitala-h2o | 298 | 0.33 | 73 | H_maleate | 5.70 | -7.9 | 6 | +0.043 |  |
| 2025-mitala-h2o | 310 | 0.33 | 70 | H_maleate | 6.37 | -8.3 | 6 | +0.051 |  |
| 2025-mitala-h2o | 310 | 0.33 | 71 | H_maleate | 6.08 | -10.1 | 7 | +0.051 |  |
| 2025-mitala-h2o | 310 | 0.33 | 72 | H_maleate | 5.83 | -10.7 | 7 | +0.054 |  |
| 2025-mitala-h2o | 310 | 0.33 | 73 | H_maleate | 5.64 | -10.0 | 7 | +0.056 |  |
| 2025-mitala-h2o | 310 | 0.33 | 74 | H_maleate | 5.40 | -8.1 | 6 | +0.059 |  |
| 2026-h2o | 283 | 0.18 | 49 | H_maleate | 6.49 | +5.8 | 5 | -0.043 | BTP, TFP, bAla, phosphate |
| 2026-h2o | 283 | 0.18 | 51 | H_maleate | 5.92 | +7.6 | 7 | -0.039 | BTP, bAla |
| 2026-h2o | 283 | 0.18 | 52 | H_maleate | 5.62 | +6.1 | 5 | -0.036 | BTP, bAla |
| 2026-h2o | 283 | 0.33 | 82 | H_maleate | 6.19 | +12.7 | 11 | -0.071 | phosphate, piperazine |
| 2026-h2o | 298 | 0.18 | 51 | H_maleate | 5.85 | +7.3 | 6 | -0.037 |  |
| 2026-h2o | 298 | 0.18 | 52 | H_maleate | 5.55 | +7.0 | 6 | -0.043 |  |
| 2026-h2o | 298 | 0.18 | 53 | H_maleate | 5.38 | +6.3 | 5 | -0.047 |  |
| 2026-h2o | 298 | 0.33 | 82 | H_maleate | 6.11 | +13.7 | 12 | -0.072 | cyanoacetate, phosphate, piperazine |
| 2026-h2o | 298 | 0.33 | 83 | H_maleate | 5.84 | +6.4 | 6 | -0.033 |  |
| 2026-h2o | 298 | 0.33 | 84 | H_maleate | 5.55 | +6.2 | 5 | -0.038 |  |
| 2026-h2o | 310 | 0.18 | 51 | H_maleate | 5.81 | +6.2 | 5 | -0.032 |  |
| 2026-h2o | 310 | 0.18 | 52 | H_maleate | 5.53 | +6.4 | 6 | -0.040 |  |
| 2026-h2o | 310 | 0.18 | 53 | H_maleate | 5.35 | +5.9 | 5 | -0.047 |  |
| 2026-h2o | 310 | 0.33 | 82 | H_maleate | 6.08 | +13.1 | 11 | -0.066 | phosphate |
| 2026-h2o | 323 | 0.18 | 50 | H_maleate | 6.01 | -9.3 | 8 | +0.045 |  |
| 2026-h2o | 323 | 0.33 | 82 | H_maleate | 6.07 | +13.4 | 12 | -0.066 | BTP, TFP, cacodylate, phosphate |
| 2026-h2o | 323 | 0.33 | 83 | H_maleate | 5.80 | +6.2 | 5 | -0.031 | BTP, bAla |
| 2026-h2o | 323 | 0.33 | 87 | H_maleate | 5.09 | +11.5 | 10 | -0.141 | BTP, acetate, bAla, cacodylate, piperazine, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_maleate", samples = [71, 72], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_maleate", samples = [71, 72, 73], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_maleate", samples = [70, 71, 72, 73, 74], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_maleate", samples = [49, 51, 52], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_maleate", samples = [82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_maleate", samples = [51, 52, 53], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_maleate", samples = [82, 83, 84], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_maleate", samples = [51, 52, 53], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_maleate", samples = [82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_maleate", samples = [50], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_maleate", samples = [82, 83, 87], reason = "..." },
```

</details>

### 2-Methylimidazole (metimid)

![metimid](plots/metimid.png)
![pKa-metimid](plots/pKa-metimid.png)
![shifts-metimid](plots/shifts-metimid.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 8 | H_metimid_CH3 | 8.70 | +5.4 | 5 | -0.043 | BTP |
| 2026-h2o | 283 | 0.03 | 2 | H_metimid_H4H5 | 9.70 | +33.1 | 33 | -1.086 | BTP, DFHBA, TFP, Tris, bAla, glycine, imidazole, piperazine |
| 2026-h2o | 283 | 0.18 | 56 | H_metimid_CH3 | 4.53 | -7.5 | 8 |  | BTP, bAla, succinate |
| 2026-h2o | 298 | 0.03 | 2 | H_metimid_H4H5 | 9.21 | +19.8 | 20 | -0.513 | BTP, DFHBA, TFP, Tris, bAla, glycine, imidazole, piperazine |
| 2026-h2o | 298 | 0.18 | 45 | H_metimid_CH3 | 7.52 | +15.9 | 16 | -0.170 |  |
| 2026-h2o | 310 | 0.03 | 2 | H_metimid_CH3 | 8.83 | -7.9 | 8 | +0.196 | BTP, DFHBA, TFP, Tris, glycine, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_metimid_H4H5 | 8.83 | +12.1 | 12 | -0.253 | BTP, DFHBA, TFP, Tris, glycine, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_metimid_CH3 | 8.66 | -6.4 | 6 | +0.203 | BTP, DFHBA, TFP, Tris, bAla, glycine, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_metimid_H4H5 | 8.66 | +8.2 | 8 | -0.219 | BTP, DFHBA, TFP, Tris, bAla, glycine, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_metimid_CH3", samples = [8], reason = "..." },
  { label = "H_metimid_H4H5", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_metimid_CH3", samples = [56], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_metimid_H4H5", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_metimid_CH3", samples = [45], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_metimid_CH3", samples = [2], reason = "..." },
  { label = "H_metimid_H4H5", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_metimid_CH3", samples = [2], reason = "..." },
  { label = "H_metimid_H4H5", samples = [2], reason = "..." },
```

</details>

### Phosphate (phosphate)

![phosphate](plots/phosphate.png)
![pKa-phosphate](plots/pKa-phosphate.png)
![shifts-phosphate](plots/shifts-phosphate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.33 | 67 | P_phosphate | 7.18 | +84.8 | 6 | +0.069 |  |
| 2025-mitala-h2o | 283 | 0.33 | 68 | P_phosphate | 6.95 | +93.3 | 7 | +0.067 |  |
| 2025-mitala-h2o | 283 | 0.33 | 69 | P_phosphate | 6.71 | +83.0 | 6 | +0.060 |  |
| 2025-mitala-h2o | 298 | 0.33 | 67 | P_phosphate | 7.08 | +76.3 | 5 | +0.058 | TFP |
| 2025-mitala-h2o | 298 | 0.33 | 68 | P_phosphate | 6.86 | +81.1 | 6 | +0.055 | TFP |
| 2025-mitala-h2o | 298 | 0.33 | 69 | P_phosphate | 6.62 | +76.6 | 6 | +0.054 |  |
| 2025-mitala-h2o | 310 | 0.33 | 66 | P_phosphate | 7.24 | +71.0 | 5 | +0.062 |  |
| 2025-mitala-h2o | 310 | 0.33 | 67 | P_phosphate | 7.01 | +87.3 | 6 | +0.062 |  |
| 2025-mitala-h2o | 310 | 0.33 | 68 | P_phosphate | 6.80 | +93.1 | 7 | +0.061 |  |
| 2025-mitala-h2o | 310 | 0.33 | 69 | P_phosphate | 6.57 | +83.5 | 6 | +0.058 |  |
| 2026-h2o | 283 | 0.18 | 46 | P_phosphate | 7.33 | -48.2 | 5 | -0.044 | TFP |
| 2026-h2o | 283 | 0.18 | 47 | P_phosphate | 7.05 | -77.3 | 8 | -0.058 | BTP, TFP |
| 2026-h2o | 283 | 0.18 | 48 | P_phosphate | 6.76 | -104.6 | 11 | -0.077 | BTP, TFP, bAla |
| 2026-h2o | 283 | 0.18 | 49 | P_phosphate | 6.49 | -73.6 | 8 | -0.065 | BTP, TFP, bAla, maleate |
| 2026-h2o | 283 | 0.33 | 78 | P_phosphate | 7.30 | -61.5 | 7 | -0.056 |  |
| 2026-h2o | 283 | 0.33 | 79 | P_phosphate | 7.01 | -56.6 | 6 | -0.041 |  |
| 2026-h2o | 283 | 0.33 | 80 | P_phosphate | 6.71 | -57.5 | 6 | -0.042 | TFP |
| 2026-h2o | 283 | 0.33 | 81 | P_phosphate | 6.45 | -50.4 | 5 | -0.044 |  |
| 2026-h2o | 283 | 0.33 | 82 | P_phosphate | 6.19 | -90.6 | 10 | -0.110 | maleate, piperazine |
| 2026-h2o | 298 | 0.18 | 46 | P_phosphate | 7.25 | -46.7 | 5 | -0.040 |  |
| 2026-h2o | 298 | 0.18 | 47 | P_phosphate | 6.96 | -58.4 | 6 | -0.041 |  |
| 2026-h2o | 298 | 0.18 | 48 | P_phosphate | 6.67 | -78.7 | 9 | -0.056 |  |
| 2026-h2o | 298 | 0.18 | 49 | P_phosphate | 6.40 | -52.2 | 6 | -0.045 | BTP |
| 2026-h2o | 298 | 0.33 | 78 | P_phosphate | 7.24 | -79.0 | 9 | -0.069 |  |
| 2026-h2o | 298 | 0.33 | 79 | P_phosphate | 6.95 | -73.1 | 8 | -0.051 |  |
| 2026-h2o | 298 | 0.33 | 80 | P_phosphate | 6.65 | -63.0 | 7 | -0.044 |  |
| 2026-h2o | 298 | 0.33 | 81 | P_phosphate | 6.39 | -54.0 | 6 | -0.045 |  |
| 2026-h2o | 298 | 0.33 | 82 | P_phosphate | 6.11 | -88.8 | 10 | -0.105 | cyanoacetate, maleate, piperazine |
| 2026-h2o | 310 | 0.18 | 47 | P_phosphate | 6.95 | -62.5 | 7 | -0.043 |  |
| 2026-h2o | 310 | 0.18 | 48 | P_phosphate | 6.64 | -75.2 | 8 | -0.052 |  |
| 2026-h2o | 310 | 0.18 | 49 | P_phosphate | 6.37 | -46.8 | 5 | -0.039 |  |
| 2026-h2o | 310 | 0.33 | 78 | P_phosphate | 7.21 | -74.8 | 8 | -0.063 |  |
| 2026-h2o | 310 | 0.33 | 79 | P_phosphate | 6.92 | -70.1 | 8 | -0.048 |  |
| 2026-h2o | 310 | 0.33 | 80 | P_phosphate | 6.62 | -59.5 | 6 | -0.040 |  |
| 2026-h2o | 310 | 0.33 | 82 | P_phosphate | 6.08 | -83.2 | 9 | -0.096 | maleate |
| 2026-h2o | 323 | 0.33 | 78 | P_phosphate | 7.17 | -46.1 | 5 | -0.036 |  |
| 2026-h2o | 323 | 0.33 | 82 | P_phosphate | 6.07 | -80.5 | 9 | -0.090 | BTP, TFP, cacodylate, maleate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "P_phosphate", samples = [67, 68, 69], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "P_phosphate", samples = [67, 68, 69], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "P_phosphate", samples = [66, 67, 68, 69], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "P_phosphate", samples = [46, 47, 48, 49], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "P_phosphate", samples = [78, 79, 80, 81, 82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "P_phosphate", samples = [46, 47, 48, 49], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "P_phosphate", samples = [78, 79, 80, 81, 82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.18 M
  { label = "P_phosphate", samples = [47, 48, 49], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "P_phosphate", samples = [78, 79, 80, 82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "P_phosphate", samples = [78, 82], reason = "..." },
```

</details>

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_piperazine | 5.24 | -15.9 | 8 | +0.160 | cacodylate |
| 2026-h2o | 283 | 0.03 | 2 | H_piperazine | 9.70 | +49.2 | 18 | -0.360 | BTP, DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid |
| 2026-h2o | 283 | 0.33 | 82 | H_piperazine | 6.19 | -14.0 | 5 | +0.052 | maleate, phosphate |
| 2026-h2o | 298 | 0.03 | 2 | H_piperazine | 9.21 | +34.0 | 13 | -0.265 | BTP, DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid |
| 2026-h2o | 298 | 0.33 | 82 | H_piperazine | 6.11 | -13.5 | 5 | +0.050 | cyanoacetate, maleate, phosphate |
| 2026-h2o | 310 | 0.03 | 2 | H_piperazine | 8.83 | +20.7 | 8 | -0.182 | BTP, DFHBA, TFP, Tris, glycine, metimid |
| 2026-h2o | 323 | 0.03 | 2 | H_piperazine | 8.66 | +21.6 | 8 | -0.161 | BTP, DFHBA, TFP, Tris, bAla, glycine, metimid |
| 2026-h2o | 323 | 0.33 | 87 | H_piperazine | 5.09 | -23.8 | 9 | +0.112 | BTP, acetate, bAla, cacodylate, maleate, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_piperazine", samples = [48], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_piperazine", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_piperazine", samples = [82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_piperazine", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_piperazine", samples = [82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_piperazine", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_piperazine", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_piperazine", samples = [87], reason = "..." },
```

</details>

### Succinate (succinate)

![succinate](plots/succinate.png)
![pKa-succinate](plots/pKa-succinate.png)
![shifts-succinate](plots/shifts-succinate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.18 | 56 | H_succinate | 4.53 | -5.8 | 6 | +0.053 | BTP, bAla, metimid |
| 2026-h2o | 283 | 0.18 | 57 | H_succinate | 4.38 | -5.6 | 6 | +0.052 | BTP, bAla |
| 2026-h2o | 298 | 0.03 | 26 | H_succinate | 3.97 | +10.2 | 10 | -0.120 | DFHBA, acetate, bAla, chloroacetate, formate |
| 2026-h2o | 298 | 0.18 | 57 | H_succinate | 4.39 | -11.5 | 12 | +0.110 | bAla |
| 2026-h2o | 323 | 0.33 | 87 | H_succinate | 5.09 | +15.3 | 15 | -0.129 | BTP, acetate, bAla, cacodylate, maleate, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_succinate", samples = [56, 57], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_succinate", samples = [26], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_succinate", samples = [57], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_succinate", samples = [87], reason = "..." },
```

</details>

### 2,4,6-Trifluorophenol (TFP)

![TFP](plots/TFP.png)
![pKa-TFP](plots/pKa-TFP.png)
![shifts-TFP](plots/shifts-TFP.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 298 | 0.33 | 63 | F_TFP_para | 7.99 | -102.3 | 7 | +0.035 |  |
| 2025-mitala-h2o | 298 | 0.33 | 64 | F_TFP_para | 7.74 | -160.3 | 11 | +0.039 |  |
| 2025-mitala-h2o | 298 | 0.33 | 65 | F_TFP_para | 7.50 | -198.0 | 14 | +0.038 |  |
| 2025-mitala-h2o | 298 | 0.33 | 66 | F_TFP_para | 7.33 | -201.2 | 14 | +0.035 |  |
| 2025-mitala-h2o | 298 | 0.33 | 67 | F_TFP_para | 7.08 | -194.4 | 13 | +0.034 | phosphate |
| 2025-mitala-h2o | 298 | 0.33 | 68 | F_TFP_para | 6.86 | -150.8 | 10 | +0.030 | phosphate |
| 2025-mitala-h2o | 310 | 0.33 | 64 | F_TFP_para | 7.62 | -146.4 | 10 | +0.033 |  |
| 2025-mitala-h2o | 310 | 0.33 | 65 | F_TFP_para | 7.40 | -167.3 | 11 | +0.031 |  |
| 2026-h2o | 283 | 0.03 | 2 | F_TFP_para | 9.70 | +113.6 | 6 |  | BTP, DFHBA, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.18 | 46 | F_TFP_para | 7.33 | +199.1 | 11 | -0.035 | phosphate |
| 2026-h2o | 283 | 0.18 | 47 | F_TFP_para | 7.05 | +279.1 | 15 | -0.053 | BTP, phosphate |
| 2026-h2o | 283 | 0.18 | 48 | F_TFP_para | 6.76 | +212.8 | 11 | -0.054 | BTP, bAla, phosphate |
| 2026-h2o | 283 | 0.18 | 49 | F_TFP_para | 6.49 | +143.3 | 8 | -0.054 | BTP, bAla, maleate, phosphate |
| 2026-h2o | 283 | 0.33 | 80 | F_TFP_para | 6.71 | +117.6 | 6 | -0.033 | phosphate |
| 2026-h2o | 298 | 0.03 | 2 | F_TFP_para | 9.21 | +113.6 | 6 |  | BTP, DFHBA, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 12 | F_TFP_para | 7.84 | -105.8 | 6 | +0.031 |  |
| 2026-h2o | 310 | 0.03 | 2 | F_TFP_para | 8.83 | +110.0 | 6 |  | BTP, DFHBA, Tris, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | F_TFP_para | 8.66 | +112.9 | 6 |  | BTP, DFHBA, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.18 | 47 | F_TFP_para | 6.92 | +191.5 | 10 | -0.031 |  |
| 2026-h2o | 323 | 0.18 | 48 | F_TFP_para | 6.61 | +169.2 | 9 | -0.033 |  |
| 2026-h2o | 323 | 0.33 | 77 | F_TFP_para | 7.43 | -270.6 | 15 | +0.055 |  |
| 2026-h2o | 323 | 0.33 | 82 | F_TFP_para | 6.07 | +133.6 | 7 | -0.059 | BTP, cacodylate, maleate, phosphate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "F_TFP_para", samples = [63, 64, 65, 66, 67, 68], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "F_TFP_para", samples = [64, 65], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "F_TFP_para", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_TFP_para", samples = [46, 47, 48, 49], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_TFP_para", samples = [80], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "F_TFP_para", samples = [2, 12], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "F_TFP_para", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "F_TFP_para", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.18 M
  { label = "F_TFP_para", samples = [47, 48], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "F_TFP_para", samples = [77, 82], reason = "..." },
```

</details>

### Tris (Tris)

![Tris](plots/Tris.png)
![pKa-Tris](plots/pKa-Tris.png)
![shifts-Tris](plots/shifts-Tris.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | H_Tris | 9.70 | +37.2 | 37 | -1.000 | BTP, DFHBA, TFP, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 2 | H_Tris | 9.21 | +19.7 | 20 | -0.488 | BTP, DFHBA, TFP, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_Tris | 8.83 | +11.1 | 11 | -0.241 | BTP, DFHBA, TFP, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_Tris | 8.66 | +7.5 | 8 | -0.217 | BTP, DFHBA, TFP, bAla, glycine, metimid, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_Tris", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_Tris", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_Tris", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_Tris", samples = [2], reason = "..." },
```

</details>

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
