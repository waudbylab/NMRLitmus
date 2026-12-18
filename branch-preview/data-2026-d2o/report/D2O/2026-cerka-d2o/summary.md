# Calibration: D2O, 2026-cerka-d2o alone

Anchor: phosphate pKa 2 (source: TODO).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2026-cerka-d2o 283 K 0.03 M | 749 | 11 | 0.011 |
| 2026-cerka-d2o 283 K 0.18 M | 745 | 10 | 0.013 |
| 2026-cerka-d2o 283 K 0.33 M | 751 | 2 | 0.008 |
| 2026-cerka-d2o 298 K 0.03 M | 753 | 4 | 0.009 |
| 2026-cerka-d2o 298 K 0.18 M | 750 | 3 | 0.012 |
| 2026-cerka-d2o 298 K 0.33 M | 747 | 4 | 0.008 |
| 2026-cerka-d2o 310 K 0.03 M | 755 | 2 | 0.009 |
| 2026-cerka-d2o 310 K 0.18 M | 747 | 4 | 0.012 |
| 2026-cerka-d2o 310 K 0.33 M | 748 | 10 | 0.008 |
| 2026-cerka-d2o 323 K 0.03 M | 750 | 13 | 0.010 |
| 2026-cerka-d2o 323 K 0.18 M | 715 | 17 | 0.012 |
| 2026-cerka-d2o 323 K 0.33 M | 712 | 6 | 0.010 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2026-cerka-d2o](plots/pH-2026-cerka-d2o.png)

## Warnings

- 2026-cerka-d2o 323 K 0.03 M: sample 1 has no informative indicator; its pH comes mainly from the electrode reading
- phosphate pKa 1: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).
- phosphate pKa 3: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | block gap | |
|---|---|---|---|---|---|---|---|
| acetate | 1 | 4.962 ± 0.0036 | 2.076 ± 0.27 | -0.02591 ± 0.028 | 0.1954 ± 0.015 | 0.023 |  |
| bAla | 1 | 3.749 ± 0.0046 | 7.628 ± 0.32 | -0.1107 ± 0.033 | 0.1008 ± 0.018 | 0.032 |  |
| bAla | 2 | 10.1 ± 0.0078 | 37.31 ± 0.81 | 0.1355 ± 0.041 | 0.3219 ± 0.031 | 0.225 |  |
| BTP | 1 | 6.892 ± 0.0026 | 51.23 ± 0.17 | -0.03681 ± 0.017 | 0.2192 ± 0.011 | 0.040 |  |
| BTP | 2 | 9.122 ± 0.0035 | 43.49 ± 0.25 | -0.1591 ± 0.021 | 0.319 ± 0.015 | 0.111 |  |
| cacodylate | 1 | 2.142 ± 0.04 | -1.51 ± 1.7 | 0.2034 ± 0.051 | 0.02923 ± 0.092 |  |  |
| cacodylate | 2 | 6.439 ± 0.0024 | -1.009 ± 0.16 | -0.08157 ± 0.017 | 0.2417 ± 0.0098 | 0.016 |  |
| chloroacetate | 1 | 3.093 ± 0.0081 | -1.794 ± 0.47 | 0.07594 ± 0.04 | 0.1643 ± 0.028 | 0.046 |  |
| DFHBA | 1 | 3.121 ± 0.0095 | -6.582 ± 0.57 | 0.2478 ± 0.049 | 0.1481 ± 0.034 | 0.054 |  |
| DFHBA | 2 | 8.576 ± 0.0025 | 18 ± 0.17 | -0.1794 ± 0.018 | 0.348 ± 0.01 | 0.026 |  |
| formate | 1 | 3.916 ± 0.0047 | 3.732 ± 0.34 | -0.3307 ± 0.035 | 0.1519 ± 0.019 | 0.025 |  |
| glycine | 1 | 2.622 ± 0.015 | 5.511 ± 0.67 | 0.02679 ± 0.039 | 0.06925 ± 0.038 |  |  |
| glycine | 2 | 9.835 ± 0.0052 | 42.17 ± 0.39 | -0.09251 ± 0.025 | 0.3336 ± 0.019 | 0.167 |  |
| imidazole | 1 | 7.15 ± 0.0022 | 39.13 ± 0.15 | 0.04002 ± 0.016 | 0.3133 ± 0.009 | 0.025 |  |
| maleate | 1 | 2.518 ± 0.029 | -1.72 ± 1.5 | 0.5194 ± 0.075 | 0.2743 ± 0.091 |  |  |
| maleate | 2 | 6.342 ± 0.0025 | -2.118 ± 0.17 | -0.1382 ± 0.018 | 0.02522 ± 0.01 | 0.027 |  |
| metimid | 1 | 8.055 ± 0.0025 | 43.24 ± 0.17 | -0.0251 ± 0.018 | 0.3217 ± 0.01 | 0.037 |  |
| phosphate | 1 | 2.155 ± 0.049 | -7.812 ± 2.8 | 0.002664 ± 0.099 | 0.004615 ± 0.098 | 0.111 | set by prior: pKa0, dH, dCp, b |
| phosphate | 2 | anchor | | | | | |
| phosphate | 3 | 12.29 ± 0.049 | 15.39 ± 2.9 | 0.006581 ± 0.1 | -0.01796 ± 0.099 | 0.229 | set by prior: pKa0, dH, dCp, b |
| piperazine | 1 | 5.546 ± 0.0025 | 34.68 ± 0.16 | 0.04641 ± 0.017 | 0.3373 ± 0.01 | 0.035 |  |
| piperazine | 2 | 9.718 ± 0.0057 | 37.68 ± 0.48 | 0.00628 ± 0.028 | 0.2065 ± 0.026 | 0.179 |  |
| succinate | 1 | 4.408 ± 0.0097 | 5.612 ± 0.66 | -0.06664 ± 0.041 | 0.1791 ± 0.043 | 0.025 |  |
| succinate | 2 | 5.818 ± 0.0075 | 2.222 ± 0.51 | -0.2254 ± 0.026 | 0.2667 ± 0.035 | 0.035 |  |
| TFP | 1 | 7.438 ± 0.0029 | 14.03 ± 0.19 | 0.08447 ± 0.022 | 0.2268 ± 0.012 | 0.028 |  |
| Tris | 1 | 8.303 ± 0.0029 | 50.7 ± 0.2 | -0.1436 ± 0.021 | 0.244 ± 0.012 | 0.039 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals. Block gap: the largest difference (pH units) between the joint fit and a block fitted on its own, over the blocks that determine the site to better than 0.05.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 298 | 0.33 | 87 | H_acetate | 5.23 | +7.8 | 8 | -0.087 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_acetate", samples = [87], reason = "..." },
```

</details>

### β-Alanine (bAla)

![bAla](plots/bAla.png)
![pKa-bAla](plots/pKa-bAla.png)
![shifts-bAla](plots/shifts-bAla.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 283 | 0.03 | 29 | H_bAla_CH2B | 3.07 | +12.2 | 12 | -0.453 |  |
| 2026-cerka-d2o | 283 | 0.03 | 30 | H_bAla_CH2B | 2.77 | +6.4 | 6 | -0.416 |  |
| 2026-cerka-d2o | 283 | 0.18 | 58 | H_bAla_CH2B | 4.72 | +8.8 | 9 | -0.278 |  |
| 2026-cerka-d2o | 283 | 0.33 | 94 | H_bAla_CH2B | 2.85 | +6.4 | 6 | -0.402 |  |
| 2026-cerka-d2o | 298 | 0.33 | 94 | H_bAla_CH2B | 2.89 | +7.1 | 7 | -0.354 |  |
| 2026-cerka-d2o | 310 | 0.03 | 26 | H_bAla_CH2A | 4.15 | +5.7 | 6 | -0.044 |  |
| 2026-cerka-d2o | 310 | 0.18 | 62 | H_bAla_CH2B | 2.91 | +10.0 | 10 | -0.425 |  |
| 2026-cerka-d2o | 310 | 0.18 | 63 | H_bAla_CH2B | 2.64 | +5.4 | 5 | -0.388 |  |
| 2026-cerka-d2o | 323 | 0.03 | 26 | H_bAla_CH2A | 4.16 | +7.3 | 7 | -0.057 | metimid |
| 2026-cerka-d2o | 323 | 0.18 | 61 | H_bAla_CH2B | 3.28 | -10.9 | 11 | +0.241 |  |
| 2026-cerka-d2o | 323 | 0.18 | 63 | H_bAla_CH2B | 2.67 | +7.0 | 7 | -0.436 |  |
| 2026-cerka-d2o | 323 | 0.33 | 79 | H_bAla_CH2B | 6.46 | +9.4 | 9 |  | TFP |
| 2026-cerka-d2o | 323 | 0.33 | 94 | H_bAla_CH2B | 2.94 | +10.4 | 10 | -0.398 |  |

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
| 2026-cerka-d2o | 283 | 0.03 | 3 | H_BTP_CH2A | 9.91 | +7.2 | 6 | -0.059 |  |
| 2026-cerka-d2o | 283 | 0.03 | 11 | H_BTP_CH2A | 8.02 | +6.8 | 5 | -0.046 |  |
| 2026-cerka-d2o | 283 | 0.03 | 12 | H_BTP_CH2A | 7.69 | +9.2 | 7 | -0.053 |  |
| 2026-cerka-d2o | 283 | 0.03 | 13 | H_BTP_CH2A | 7.38 | +8.0 | 6 | -0.049 |  |
| 2026-cerka-d2o | 283 | 0.03 | 15 | H_BTP_CH2A | 6.74 | -9.5 | 7 | +0.129 | piperazine |
| 2026-cerka-d2o | 283 | 0.03 | 17 | H_BTP_CH2B | 6.46 | -13.1 | 9 | +0.355 |  |
| 2026-cerka-d2o | 283 | 0.18 | 37 | H_BTP_CH2A | 9.36 | -17.0 | 13 | +0.133 |  |
| 2026-cerka-d2o | 283 | 0.18 | 43 | H_BTP_CH2B | 7.94 | +25.2 | 18 | -0.164 |  |
| 2026-cerka-d2o | 283 | 0.18 | 44 | H_BTP_CH2B | 7.61 | -13.8 | 10 | +0.095 |  |
| 2026-cerka-d2o | 283 | 0.18 | 47 | H_BTP_CH2B | 6.65 | +9.5 | 7 | -0.250 |  |
| 2026-cerka-d2o | 283 | 0.18 | 48 | H_BTP_CH2B | 6.72 | +9.6 | 7 | -0.223 |  |
| 2026-cerka-d2o | 298 | 0.03 | 12 | H_BTP_CH2A | 7.59 | +6.7 | 5 | -0.046 |  |
| 2026-cerka-d2o | 298 | 0.03 | 13 | H_BTP_CH2A | 7.29 | +7.2 | 6 | -0.041 |  |
| 2026-cerka-d2o | 298 | 0.03 | 13 | H_BTP_CH2B | 7.29 | +12.5 | 9 | -0.085 |  |
| 2026-cerka-d2o | 298 | 0.18 | 49 | H_BTP_CH2B | 6.31 | -13.5 | 10 | +0.279 |  |
| 2026-cerka-d2o | 298 | 0.33 | 78 | H_BTP_CH2A | 6.82 | -10.0 | 8 | +0.080 |  |
| 2026-cerka-d2o | 298 | 0.33 | 80 | H_BTP_CH2B | 6.56 | +9.9 | 7 | -0.144 |  |
| 2026-cerka-d2o | 310 | 0.33 | 82 | H_BTP_CH2A | 5.90 | -11.3 | 9 | +0.237 |  |
| 2026-cerka-d2o | 310 | 0.33 | 77 | H_BTP_CH2B | 7.13 | +20.5 | 14 | -0.133 |  |
| 2026-cerka-d2o | 310 | 0.33 | 81 | H_BTP_CH2B | 6.21 | +10.5 | 7 | -0.159 |  |
| 2026-cerka-d2o | 323 | 0.03 | 9 | H_BTP_CH2A | 8.30 | +8.2 | 6 | -0.060 |  |
| 2026-cerka-d2o | 323 | 0.03 | 12 | H_BTP_CH2A | 7.56 | -9.4 | 7 | +0.104 |  |
| 2026-cerka-d2o | 323 | 0.03 | 15 | H_BTP_CH2A | 6.59 | +9.1 | 7 | -0.049 |  |
| 2026-cerka-d2o | 323 | 0.03 | 25 | H_BTP_CH2A | 4.91 | +10.7 | 8 | -0.515 |  |
| 2026-cerka-d2o | 323 | 0.03 | 17 | H_BTP_CH2B | 6.27 | -7.1 | 5 | +0.051 | cacodylate, imidazole, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 44 | H_BTP_CH2A | 7.44 | +7.0 | 5 | -0.060 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_BTP_CH2A | 6.59 | +10.0 | 8 | -0.052 | TFP, cacodylate, imidazole, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 51 | H_BTP_CH2B | 5.81 | -13.0 | 9 | +0.200 | maleate |
| 2026-cerka-d2o | 323 | 0.33 | 81 | H_BTP_CH2A | 6.18 | +12.5 | 10 | -0.092 | TFP |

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
  { label = "H_BTP_CH2A", samples = [12, 13], reason = "..." },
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
  { label = "H_BTP_CH2B", samples = [17], reason = "..." },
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
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_cacodylate | 6.48 | -14.1 | 14 | +0.063 | TFP, imidazole, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.03 | 17 | H_cacodylate | 6.27 | -7.5 | 7 | +0.034 | BTP, imidazole, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_cacodylate | 6.59 | +19.7 | 20 | -0.093 | BTP, TFP, imidazole, maleate, phosphate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_cacodylate", samples = [80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_cacodylate", samples = [17], reason = "..." },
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
| 2026-cerka-d2o | 283 | 0.18 | 39 | H_DFHBA | 8.78 | +8.5 | 6 | -0.041 |  |
| 2026-cerka-d2o | 283 | 0.18 | 42 | H_DFHBA | 8.23 | +7.0 | 5 | -0.032 |  |
| 2026-cerka-d2o | 298 | 0.18 | 39 | H_DFHBA | 8.60 | +6.9 | 5 | -0.033 |  |
| 2026-cerka-d2o | 323 | 0.18 | 39 | H_DFHBA | 8.43 | +7.0 | 5 | -0.035 |  |
| 2026-cerka-d2o | 323 | 0.18 | 41 | H_DFHBA | 8.25 | +7.1 | 5 | -0.031 | imidazole |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_DFHBA", samples = [39, 42], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.18 M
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

No possible outliers.

### Imidazole (imidazole)

![imidazole](plots/imidazole.png)
![pKa-imidazole](plots/pKa-imidazole.png)
![shifts-imidazole](plots/shifts-imidazole.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_imidazole_H2 | 6.48 | +25.2 | 18 | -0.079 | TFP, cacodylate, maleate, phosphate |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_imidazole_H4H5 | 6.48 | -7.1 | 7 | +0.059 | TFP, cacodylate, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.03 | 3 | H_imidazole_H2 | 9.33 | +11.1 | 8 |  |  |
| 2026-cerka-d2o | 323 | 0.03 | 17 | H_imidazole_H2 | 6.27 | +14.9 | 11 | -0.036 | BTP, cacodylate, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 34 | H_imidazole_H2 | 9.69 | -9.5 | 7 |  |  |
| 2026-cerka-d2o | 323 | 0.18 | 41 | H_imidazole_H2 | 8.25 | -23.7 | 17 | +0.340 | DFHBA |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_imidazole_H2 | 6.59 | -26.4 | 19 | +0.053 | BTP, TFP, cacodylate, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_imidazole_H4H5 | 6.59 | +14.5 | 14 | -0.076 | BTP, TFP, cacodylate, maleate, phosphate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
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
| 2026-cerka-d2o | 283 | 0.18 | 51 | H_maleate | 5.97 | +6.4 | 6 | -0.033 | piperazine |
| 2026-cerka-d2o | 298 | 0.18 | 51 | H_maleate | 5.88 | +6.3 | 6 | -0.033 |  |
| 2026-cerka-d2o | 310 | 0.18 | 51 | H_maleate | 5.84 | +6.9 | 6 | -0.035 |  |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_maleate | 6.48 | -9.9 | 9 | +0.070 | TFP, cacodylate, imidazole, phosphate |
| 2026-cerka-d2o | 323 | 0.03 | 17 | H_maleate | 6.27 | -7.9 | 7 | +0.039 | BTP, cacodylate, imidazole, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 47 | H_maleate | 6.59 | +15.6 | 14 | -0.116 | BTP, TFP, cacodylate, imidazole, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 51 | H_maleate | 5.81 | +8.0 | 7 | -0.041 | BTP |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_maleate", samples = [51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_maleate", samples = [51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_maleate", samples = [51], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_maleate", samples = [80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_maleate", samples = [17], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_maleate", samples = [47, 51], reason = "..." },
```

</details>

### 2-Methylimidazole (metimid)

![metimid](plots/metimid.png)
![pKa-metimid](plots/pKa-metimid.png)
![shifts-metimid](plots/shifts-metimid.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 283 | 0.33 | 77 | H_metimid_CH3 | 7.25 | -6.1 | 6 | +0.308 |  |
| 2026-cerka-d2o | 310 | 0.03 | 7 | H_metimid_CH3 | 8.52 | +8.3 | 8 | -0.096 |  |
| 2026-cerka-d2o | 310 | 0.18 | 44 | H_metimid_CH3 | 7.49 | -13.6 | 14 | +0.118 |  |
| 2026-cerka-d2o | 323 | 0.03 | 26 | H_metimid_CH3 | 4.16 | -12.0 | 12 |  | bAla |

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
| 2026-cerka-d2o | 310 | 0.33 | 80 | P_phosphate | 6.48 | +87.0 | 17 | +0.070 | TFP, cacodylate, imidazole, maleate |
| 2026-cerka-d2o | 323 | 0.03 | 17 | P_phosphate | 6.27 | +31.8 | 6 | +0.045 | BTP, cacodylate, imidazole, maleate |
| 2026-cerka-d2o | 323 | 0.18 | 47 | P_phosphate | 6.59 | -119.4 | 24 | -0.087 | BTP, TFP, cacodylate, imidazole, maleate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "P_phosphate", samples = [80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "P_phosphate", samples = [17], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "P_phosphate", samples = [47], reason = "..." },
```

</details>

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-cerka-d2o | 283 | 0.03 | 14 | H_piperazine | 7.05 | +7.9 | 6 | -0.082 |  |
| 2026-cerka-d2o | 283 | 0.03 | 15 | H_piperazine | 6.74 | +7.8 | 6 | -0.048 | BTP |
| 2026-cerka-d2o | 283 | 0.03 | 16 | H_piperazine | 6.80 | +8.4 | 6 | -0.057 |  |
| 2026-cerka-d2o | 283 | 0.18 | 51 | H_piperazine | 5.97 | -8.3 | 6 | +0.034 | maleate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_piperazine", samples = [14, 15, 16], reason = "..." },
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
| 2026-cerka-d2o | 298 | 0.03 | 15 | H_TFP | 6.65 | -11.0 | 7 | +0.203 |  |
| 2026-cerka-d2o | 310 | 0.33 | 75 | H_TFP | 7.75 | -11.5 | 7 | +0.147 |  |
| 2026-cerka-d2o | 310 | 0.33 | 80 | H_TFP | 6.48 | +9.9 | 6 | -0.202 | cacodylate, imidazole, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.03 | 16 | H_TFP | 6.65 | +11.6 | 7 | -0.153 |  |
| 2026-cerka-d2o | 323 | 0.18 | 47 | F_TFP_ortho | 6.59 | +85.1 | 9 | -0.090 | BTP, cacodylate, imidazole, maleate, phosphate |
| 2026-cerka-d2o | 323 | 0.18 | 48 | H_TFP | 6.57 | +12.7 | 8 | -0.180 |  |
| 2026-cerka-d2o | 323 | 0.33 | 79 | H_TFP | 6.46 | -13.7 | 8 | +0.236 | bAla |
| 2026-cerka-d2o | 323 | 0.33 | 81 | H_TFP | 6.18 | -13.5 | 8 | +0.378 | BTP |
| 2026-cerka-d2o | 323 | 0.33 | 89 | H_TFP | 5.14 | +10.7 | 6 |  |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-cerka-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_TFP", samples = [15], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_TFP", samples = [75, 80], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.03 M
  { label = "H_TFP", samples = [16], reason = "..." },
# data/datasets/2026-cerka-d2o/dataset.toml, block 323 K, 0.18 M
  { label = "F_TFP_ortho", samples = [47], reason = "..." },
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
