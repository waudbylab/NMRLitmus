# Calibration: H2O, 2026-h2o alone

Anchor: phosphate pKa 2 (source: PLACEHOLDER (computed, not a literature table)).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2026-h2o 298 K 0.03 M | 796 | 28 | 0.014 |
| 2026-h2o 283 K 0.03 M | 793 | 23 | 0.019 |
| 2026-h2o 310 K 0.03 M | 798 | 20 | 0.013 |
| 2026-h2o 323 K 0.03 M | 798 | 21 | 0.014 |
| 2026-h2o 298 K 0.18 M | 794 | 8 | 0.015 |
| 2026-h2o 283 K 0.18 M | 794 | 42 | 0.021 |
| 2026-h2o 310 K 0.18 M | 797 | 4 | 0.013 |
| 2026-h2o 323 K 0.18 M | 799 | 4 | 0.014 |
| 2026-h2o 298 K 0.33 M | 796 | 2 | 0.012 |
| 2026-h2o 283 K 0.33 M | 797 | 5 | 0.015 |
| 2026-h2o 310 K 0.33 M | 798 | 2 | 0.010 |
| 2026-h2o 323 K 0.33 M | 799 | 38 | 0.019 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2026-h2o](plots/pH-2026-h2o.png)

## Warnings

- bAla pKa 1: dCp fitted -1.6 kJ/mol/K, far from its prior 0 ± 0.3; usually a sign that something else in the data is wrong.
- cacodylate pKa 1: dCp fitted -0.906 kJ/mol/K, far from its prior 0 ± 0.3; usually a sign that something else in the data is wrong.
- chloroacetate pKa 1: dCp fitted -0.978 kJ/mol/K, far from its prior 0 ± 0.3; usually a sign that something else in the data is wrong.
- cyanoacetate pKa 1: dCp fitted -0.986 kJ/mol/K, far from its prior 0 ± 0.3; usually a sign that something else in the data is wrong.
- formate pKa 1: dCp fitted -1.03 kJ/mol/K, far from its prior 0 ± 0.3; usually a sign that something else in the data is wrong.
- glycine pKa 1: dCp fitted -1.1 kJ/mol/K, far from its prior 0 ± 0.3; usually a sign that something else in the data is wrong.
- phosphate pKa 1: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).
- phosphate pKa 3: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | block gap | |
|---|---|---|---|---|---|---|---|
| acetate | 1 | 4.789 ± 0.0051 | 0.769 ± 0.35 | -0.4047 ± 0.037 | 0.3752 ± 0.02 | 0.068 |  |
| bAla | 1 | 3.476 ± 0.0065 | 9.588 ± 0.42 | -1.598 ± 0.044 | 0.8072 ± 0.025 | 0.211 |  |
| bAla | 2 | 10.19 ± 0.01 | 45.85 ± 0.48 | -0.2501 ± 0.034 | 0.08389 ± 0.034 | 0.625 |  |
| BTP | 1 | 6.758 ± 0.0038 | 46.5 ± 0.25 | 0.4734 ± 0.025 | 0.002915 ± 0.016 | 0.074 |  |
| BTP | 2 | 9.027 ± 0.0048 | 42.35 ± 0.32 | -0.1284 ± 0.028 | 0.02577 ± 0.019 | 0.231 |  |
| cacodylate | 1 | 1.865 ± 0.021 | 2.52 ± 1.4 | -0.9055 ± 0.059 | 0.5793 ± 0.081 |  |  |
| cacodylate | 2 | 6.29 ± 0.0036 | -2.298 ± 0.24 | -0.04393 ± 0.026 | 0.2511 ± 0.015 | 0.017 |  |
| chloroacetate | 1 | 2.865 ± 0.0081 | -0.2293 ± 0.53 | -0.9785 ± 0.051 | 0.6763 ± 0.032 | 0.197 |  |
| cyanoacetate | 1 | 2.528 ± 0.0096 | 1.454 ± 0.64 | -0.986 ± 0.051 | 0.6971 ± 0.039 | 0.192 |  |
| DFHBA | 1 | 2.901 ± 0.01 | -4.705 ± 0.66 | -0.7589 ± 0.064 | 0.655 ± 0.04 | 0.186 |  |
| DFHBA | 2 | 8.359 ± 0.0037 | 14.25 ± 0.24 | -0.04187 ± 0.025 | 0.3502 ± 0.015 | 0.025 |  |
| formate | 1 | 3.73 ± 0.0068 | 3.767 ± 0.44 | -1.028 ± 0.046 | 0.5858 ± 0.026 | 0.156 |  |
| glycine | 1 | 2.386 ± 0.0094 | 9.013 ± 0.62 | -1.097 ± 0.052 | 0.6274 ± 0.037 | 0.252 |  |
| glycine | 2 | 9.522 ± 0.0055 | 42.8 ± 0.35 | -0.1822 ± 0.031 | 1.11 ± 0.023 | 0.191 |  |
| imidazole | 1 | 7.018 ± 0.0033 | 36.27 ± 0.22 | 0.09032 ± 0.023 | 0.263 ± 0.013 | 0.020 |  |
| maleate | 1 | 2.151 ± 0.023 | 3.469 ± 1.6 | -0.4798 ± 0.1 | 0.6128 ± 0.1 |  |  |
| maleate | 2 | 6.309 ± 0.0037 | -3.767 ± 0.25 | -0.1381 ± 0.026 | 0.0931 ± 0.015 | 0.020 |  |
| metimid | 1 | 7.919 ± 0.0036 | 40.08 ± 0.24 | 0.08572 ± 0.025 | 0.2841 ± 0.015 | 0.025 |  |
| phosphate | 1 | 2.208 ± 0.04 | -10.29 ± 2.7 | -0.0312 ± 0.098 | 0.05801 ± 0.095 | 0.216 | set by prior: pKa0, dH, dCp, b |
| phosphate | 2 | anchor | | | | | |
| phosphate | 3 | 12.23 ± 0.049 | 15.04 ± 2.7 | 0.02087 ± 0.097 | -0.1436 ± 0.095 | 0.321 | set by prior: pKa0, dH, dCp, b |
| piperazine | 1 | 5.415 ± 0.0037 | 32.79 ± 0.24 | -0.01324 ± 0.026 | 0.2864 ± 0.015 | 0.034 |  |
| piperazine | 2 | 9.733 ± 0.0077 | 44.92 ± 0.41 | -0.2123 ± 0.032 | 0.1588 ± 0.028 | 0.277 |  |
| succinate | 1 | 4.177 ± 0.014 | 7.476 ± 0.86 | -0.7566 ± 0.057 | 0.7718 ± 0.061 | 0.211 |  |
| succinate | 2 | 5.663 ± 0.01 | 1.322 ± 0.74 | -0.165 ± 0.04 | 0.4242 ± 0.052 | 0.138 |  |
| TFP | 1 | 7.252 ± 0.004 | 11.51 ± 0.27 | 0.1887 ± 0.029 | 0.2088 ± 0.016 | 0.026 |  |
| Tris | 1 | 8.112 ± 0.0042 | 47.14 ± 0.28 | -0.04354 ± 0.029 | 0.2386 ± 0.017 | 0.024 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals. Block gap: the largest difference (pH units) between the joint fit and a block fitted on its own, over the blocks that determine the site to better than 0.05.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.18 | 54 | H_acetate | 5.22 | +8.1 | 8 | -0.106 | BTP, bAla |
| 2026-h2o | 283 | 0.33 | 88 | H_acetate | 4.23 | +6.6 | 7 | -0.100 |  |
| 2026-h2o | 283 | 0.33 | 89 | H_acetate | 4.56 | +5.8 | 6 | -0.063 |  |
| 2026-h2o | 283 | 0.33 | 90 | H_acetate | 4.13 | +5.3 | 5 | -0.094 |  |
| 2026-h2o | 298 | 0.03 | 26 | H_acetate | 3.97 | +5.0 | 5 | -0.098 | DFHBA, bAla, chloroacetate, formate, succinate |
| 2026-h2o | 323 | 0.33 | 84 | H_acetate | 5.48 | -5.2 | 5 | +0.080 | BTP, bAla |
| 2026-h2o | 323 | 0.33 | 85 | H_acetate | 5.32 | -5.3 | 5 | +0.065 | BTP, bAla |
| 2026-h2o | 323 | 0.33 | 87 | H_acetate | 5.05 | +11.3 | 11 | -0.109 | BTP, bAla, cacodylate, imidazole, maleate, piperazine, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_acetate", samples = [54], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_acetate", samples = [88, 89, 90], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_acetate", samples = [26], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_acetate", samples = [84, 85, 87], reason = "..." },
```

</details>

### β-Alanine (bAla)

![bAla](plots/bAla.png)
![pKa-bAla](plots/pKa-bAla.png)
![shifts-bAla](plots/shifts-bAla.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | H_bAla_CH2COO | 9.70 | +14.1 | 9 | -0.347 | BTP, DFHBA, TFP, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.18 | 56 | H_bAla_CH2COO | 4.54 | -12.2 | 8 | +0.131 | BTP, formate, metimid, succinate |
| 2026-h2o | 283 | 0.18 | 57 | H_bAla_CH2COO | 4.41 | -13.4 | 8 | +0.122 | BTP, formate, succinate |
| 2026-h2o | 283 | 0.18 | 58 | H_bAla_CH2COO | 3.92 | -11.6 | 7 | +0.080 | BTP |
| 2026-h2o | 283 | 0.18 | 59 | H_bAla_CH2COO | 3.50 | -13.4 | 8 | +0.120 | formate, glycine |
| 2026-h2o | 283 | 0.18 | 48 | H_bAla_CH2N | 6.73 | +59.7 | 7 |  | BTP, TFP, phosphate |
| 2026-h2o | 283 | 0.18 | 49 | H_bAla_CH2N | 6.46 | +74.4 | 9 |  | BTP, TFP, phosphate |
| 2026-h2o | 283 | 0.18 | 50 | H_bAla_CH2N | 6.14 | +86.1 | 10 |  | BTP |
| 2026-h2o | 283 | 0.18 | 51 | H_bAla_CH2N | 5.90 | +87.9 | 11 |  | BTP |
| 2026-h2o | 283 | 0.18 | 52 | H_bAla_CH2N | 5.60 | +89.7 | 11 |  | BTP |
| 2026-h2o | 283 | 0.18 | 53 | H_bAla_CH2N | 5.41 | +89.7 | 11 |  | BTP |
| 2026-h2o | 283 | 0.18 | 54 | H_bAla_CH2N | 5.22 | +88.8 | 11 |  | BTP, acetate |
| 2026-h2o | 283 | 0.18 | 55 | H_bAla_CH2N | 4.91 | +85.1 | 10 | -4.510 | BTP |
| 2026-h2o | 283 | 0.18 | 56 | H_bAla_CH2N | 4.54 | +75.8 | 9 | -2.211 | BTP, formate, metimid, succinate |
| 2026-h2o | 283 | 0.18 | 57 | H_bAla_CH2N | 4.41 | +70.8 | 8 | -1.739 | BTP, formate, succinate |
| 2026-h2o | 283 | 0.18 | 58 | H_bAla_CH2N | 3.92 | +46.8 | 6 | -0.882 | BTP |
| 2026-h2o | 298 | 0.03 | 2 | H_bAla_CH2COO | 9.22 | +11.0 | 7 | -0.281 | BTP, DFHBA, TFP, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 26 | H_bAla_CH2COO | 3.97 | -27.9 | 17 | +0.232 | DFHBA, acetate, chloroacetate, formate, succinate |
| 2026-h2o | 298 | 0.18 | 57 | H_bAla_CH2COO | 4.39 | +14.7 | 9 | -0.165 | succinate |
| 2026-h2o | 323 | 0.33 | 88 | H_bAla_CH2COO | 4.17 | -17.5 | 11 | +0.116 | BTP |
| 2026-h2o | 323 | 0.33 | 89 | H_bAla_CH2COO | 4.50 | -17.8 | 11 | +0.155 | BTP, formate |
| 2026-h2o | 323 | 0.33 | 90 | H_bAla_CH2COO | 4.08 | -16.1 | 10 | +0.105 | BTP |
| 2026-h2o | 323 | 0.33 | 91 | H_bAla_CH2COO | 3.70 | -10.6 | 7 | +0.078 |  |
| 2026-h2o | 323 | 0.33 | 83 | H_bAla_CH2N | 5.77 | +67.1 | 8 |  | BTP |
| 2026-h2o | 323 | 0.33 | 84 | H_bAla_CH2N | 5.48 | +80.9 | 10 |  | BTP, acetate |
| 2026-h2o | 323 | 0.33 | 85 | H_bAla_CH2N | 5.32 | +85.0 | 10 |  | BTP, acetate |
| 2026-h2o | 323 | 0.33 | 86 | H_bAla_CH2N | 5.18 | +86.1 | 10 |  | BTP |
| 2026-h2o | 323 | 0.33 | 87 | H_bAla_CH2N | 5.05 | +88.8 | 11 | -4.889 | BTP, acetate, cacodylate, imidazole, maleate, piperazine, succinate |
| 2026-h2o | 323 | 0.33 | 88 | H_bAla_CH2N | 4.17 | +59.3 | 7 | -1.036 | BTP |
| 2026-h2o | 323 | 0.33 | 89 | H_bAla_CH2N | 4.50 | +74.5 | 9 | -1.701 | BTP, formate |
| 2026-h2o | 323 | 0.33 | 90 | H_bAla_CH2N | 4.08 | +54.4 | 7 | -0.926 | BTP |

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
| 2026-h2o | 283 | 0.03 | 2 | H_BTP_CH2OH | 9.70 | +32.6 | 33 | -0.589 | DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 2 | H_BTP_CH2central | 9.70 | -31.7 | 16 | +0.222 | DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 8 | H_BTP_CH2central | 8.70 | -14.4 | 7 | +0.146 | metimid |
| 2026-h2o | 283 | 0.03 | 13 | H_BTP_CH2central | 7.66 | +12.1 | 6 | -0.075 |  |
| 2026-h2o | 283 | 0.03 | 14 | H_BTP_CH2central | 7.40 | +12.1 | 6 | -0.069 | phosphate |
| 2026-h2o | 283 | 0.03 | 15 | H_BTP_CH2central | 7.15 | -15.6 | 8 | +0.096 |  |
| 2026-h2o | 283 | 0.18 | 47 | H_BTP_CH2N | 7.01 | -45.3 | 7 | +0.468 | TFP |
| 2026-h2o | 283 | 0.18 | 48 | H_BTP_CH2N | 6.73 | -58.0 | 9 | +0.916 | TFP, bAla, phosphate |
| 2026-h2o | 283 | 0.18 | 49 | H_BTP_CH2N | 6.46 | -71.4 | 11 | +1.851 | TFP, bAla, phosphate |
| 2026-h2o | 283 | 0.18 | 50 | H_BTP_CH2N | 6.14 | -79.4 | 12 |  | bAla |
| 2026-h2o | 283 | 0.18 | 51 | H_BTP_CH2N | 5.90 | -83.6 | 12 |  | bAla |
| 2026-h2o | 283 | 0.18 | 52 | H_BTP_CH2N | 5.60 | -85.3 | 13 |  | bAla |
| 2026-h2o | 283 | 0.18 | 53 | H_BTP_CH2N | 5.41 | -86.1 | 13 |  | bAla |
| 2026-h2o | 283 | 0.18 | 54 | H_BTP_CH2N | 5.22 | -85.8 | 13 |  | acetate, bAla |
| 2026-h2o | 283 | 0.18 | 55 | H_BTP_CH2N | 4.91 | -83.5 | 12 |  | bAla |
| 2026-h2o | 283 | 0.18 | 56 | H_BTP_CH2N | 4.54 | -76.5 | 11 |  | bAla, formate, metimid, succinate |
| 2026-h2o | 283 | 0.18 | 57 | H_BTP_CH2N | 4.41 | -71.2 | 10 |  | bAla, formate, succinate |
| 2026-h2o | 283 | 0.18 | 58 | H_BTP_CH2N | 3.92 | -45.2 | 7 |  | bAla |
| 2026-h2o | 298 | 0.03 | 2 | H_BTP_CH2OH | 9.22 | +20.7 | 21 | -0.356 | DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 2 | H_BTP_CH2central | 9.22 | +53.9 | 27 | -0.358 | DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 6 | H_BTP_CH2central | 9.00 | -11.8 | 6 | +0.077 | glycine |
| 2026-h2o | 298 | 0.18 | 49 | H_BTP_CH2OH | 6.37 | -13.9 | 14 | +0.434 |  |
| 2026-h2o | 310 | 0.03 | 2 | H_BTP_CH2N | 8.84 | +47.0 | 7 | -0.199 | DFHBA, TFP, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_BTP_CH2OH | 8.84 | +11.7 | 12 | -0.194 | DFHBA, TFP, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_BTP_CH2central | 8.84 | +29.2 | 15 | -0.188 | DFHBA, TFP, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_BTP_CH2N | 8.68 | +43.3 | 6 | -0.185 | DFHBA, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_BTP_CH2OH | 8.68 | +10.1 | 10 | -0.171 | DFHBA, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_BTP_CH2central | 8.68 | +27.1 | 14 | -0.179 | DFHBA, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 14 | H_BTP_CH2central | 7.32 | -14.4 | 7 | +0.163 |  |
| 2026-h2o | 323 | 0.33 | 82 | H_BTP_CH2N | 6.04 | -38.7 | 6 | +0.380 | TFP, maleate, phosphate |
| 2026-h2o | 323 | 0.33 | 83 | H_BTP_CH2N | 5.77 | -60.4 | 9 | +0.852 | bAla |
| 2026-h2o | 323 | 0.33 | 84 | H_BTP_CH2N | 5.48 | -75.7 | 11 | +1.781 | acetate, bAla |
| 2026-h2o | 323 | 0.33 | 85 | H_BTP_CH2N | 5.32 | -80.6 | 12 | +2.597 | acetate, bAla |
| 2026-h2o | 323 | 0.33 | 86 | H_BTP_CH2N | 5.18 | -83.2 | 12 |  | bAla |
| 2026-h2o | 323 | 0.33 | 87 | H_BTP_CH2N | 5.05 | -72.3 | 11 |  | acetate, bAla, cacodylate, imidazole, maleate, piperazine, succinate |
| 2026-h2o | 323 | 0.33 | 88 | H_BTP_CH2N | 4.17 | -60.8 | 9 |  | bAla |
| 2026-h2o | 323 | 0.33 | 89 | H_BTP_CH2N | 4.50 | -77.2 | 11 |  | bAla, formate |
| 2026-h2o | 323 | 0.33 | 90 | H_BTP_CH2N | 4.08 | -55.0 | 8 |  | bAla |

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
| 2026-h2o | 323 | 0.33 | 87 | H_cacodylate | 5.05 | +5.9 | 6 | -0.120 | BTP, acetate, bAla, imidazole, maleate, piperazine, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_cacodylate", samples = [87], reason = "..." },
```

</details>

### Chloroacetate (chloroacetate)

![chloroacetate](plots/chloroacetate.png)
![pKa-chloroacetate](plots/pKa-chloroacetate.png)
![shifts-chloroacetate](plots/shifts-chloroacetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 298 | 0.03 | 26 | H_chloroacetate | 3.97 | +5.4 | 5 | -0.184 | DFHBA, acetate, bAla, formate, succinate |
| 2026-h2o | 323 | 0.03 | 6 | H_chloroacetate | 8.65 | -5.9 | 6 |  | glycine |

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
| 2026-h2o | 298 | 0.33 | 82 | H_cyanoacetate | 6.06 | +5.2 | 5 |  | phosphate |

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
| 2026-h2o | 283 | 0.03 | 2 | F_DFHBA | 9.70 | +157.8 | 9 |  | BTP, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 2 | H_DFHBA | 9.70 | +34.2 | 24 | -1.020 | BTP, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 6 | H_DFHBA | 9.15 | -20.1 | 14 | +0.204 | glycine |
| 2026-h2o | 298 | 0.03 | 2 | F_DFHBA | 9.22 | +145.6 | 8 | -0.459 | BTP, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 26 | F_DFHBA | 3.97 | +117.0 | 7 | -0.172 | acetate, bAla, chloroacetate, formate, succinate |
| 2026-h2o | 298 | 0.03 | 2 | H_DFHBA | 9.22 | +29.7 | 21 | -0.434 | BTP, TFP, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | F_DFHBA | 8.84 | +115.0 | 7 | -0.213 | BTP, TFP, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_DFHBA | 8.84 | +22.1 | 16 | -0.192 | BTP, TFP, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 310 | 0.18 | 38 | H_DFHBA | 8.69 | -8.9 | 6 | +0.073 |  |
| 2026-h2o | 323 | 0.03 | 2 | F_DFHBA | 8.68 | +123.3 | 7 | -0.201 | BTP, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_DFHBA | 8.68 | +21.8 | 15 | -0.169 | BTP, TFP, Tris, glycine, metimid, piperazine |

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
| 2026-h2o | 283 | 0.18 | 56 | H_formate | 4.54 | +5.8 | 6 | +0.088 | BTP, bAla, metimid, succinate |
| 2026-h2o | 283 | 0.18 | 57 | H_formate | 4.41 | +5.9 | 6 | +0.073 | BTP, bAla, succinate |
| 2026-h2o | 283 | 0.18 | 59 | H_formate | 3.50 | +5.9 | 6 | +0.055 | bAla, glycine |
| 2026-h2o | 298 | 0.03 | 26 | H_formate | 3.97 | -15.0 | 15 | -0.137 | DFHBA, acetate, bAla, chloroacetate, succinate |
| 2026-h2o | 323 | 0.18 | 59 | H_formate | 3.65 | -5.1 | 5 | -0.045 |  |
| 2026-h2o | 323 | 0.33 | 89 | H_formate | 4.50 | +5.3 | 5 | +0.070 | BTP, bAla |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_formate", samples = [56, 57, 59], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_formate", samples = [26], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_formate", samples = [59], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_formate", samples = [89], reason = "..." },
```

</details>

### Glycine (glycine)

![glycine](plots/glycine.png)
![pKa-glycine](plots/pKa-glycine.png)
![shifts-glycine](plots/shifts-glycine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | H_glycine | 9.70 | -83.8 | 44 | +0.485 | BTP, DFHBA, TFP, Tris, bAla, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 3 | H_glycine | 10.04 | +18.4 | 10 | -0.103 |  |
| 2026-h2o | 283 | 0.03 | 4 | H_glycine | 9.55 | +13.6 | 7 | -0.087 |  |
| 2026-h2o | 283 | 0.03 | 5 | H_glycine | 9.47 | +20.8 | 11 | -0.145 |  |
| 2026-h2o | 283 | 0.03 | 6 | H_glycine | 9.15 | +11.8 | 6 | -0.127 | DFHBA |
| 2026-h2o | 283 | 0.18 | 35 | H_glycine | 9.89 | +11.6 | 6 | -0.061 |  |
| 2026-h2o | 283 | 0.18 | 36 | H_glycine | 9.56 | +12.6 | 7 | -0.085 |  |
| 2026-h2o | 283 | 0.18 | 59 | H_glycine | 3.50 | +22.4 | 12 | -0.254 | bAla, formate |
| 2026-h2o | 298 | 0.03 | 1 | H_glycine | 10.13 | +23.3 | 12 | -0.207 |  |
| 2026-h2o | 298 | 0.03 | 2 | H_glycine | 9.22 | -105.3 | 55 | +0.620 | BTP, DFHBA, TFP, Tris, bAla, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 3 | H_glycine | 9.78 | +13.1 | 7 | -0.079 |  |
| 2026-h2o | 298 | 0.03 | 4 | H_glycine | 9.41 | +20.2 | 11 | -0.109 |  |
| 2026-h2o | 298 | 0.03 | 5 | H_glycine | 9.24 | +21.0 | 11 | -0.122 |  |
| 2026-h2o | 298 | 0.03 | 6 | H_glycine | 9.00 | +20.9 | 11 | -0.150 | BTP |
| 2026-h2o | 298 | 0.03 | 7 | H_glycine | 8.79 | +15.1 | 8 | -0.145 |  |
| 2026-h2o | 298 | 0.03 | 8 | H_glycine | 8.59 | +10.6 | 6 | -0.143 |  |
| 2026-h2o | 298 | 0.18 | 36 | H_glycine | 9.34 | +11.0 | 6 | -0.061 |  |
| 2026-h2o | 298 | 0.18 | 37 | H_glycine | 9.15 | +10.7 | 6 | -0.071 |  |
| 2026-h2o | 310 | 0.03 | 2 | H_glycine | 8.84 | -143.5 | 76 | +0.896 | BTP, DFHBA, TFP, Tris, imidazole, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 3 | H_glycine | 9.52 | +11.5 | 6 | -0.069 |  |
| 2026-h2o | 310 | 0.03 | 4 | H_glycine | 9.13 | +18.7 | 10 | -0.099 |  |
| 2026-h2o | 310 | 0.03 | 5 | H_glycine | 9.02 | +20.3 | 11 | -0.111 |  |
| 2026-h2o | 310 | 0.03 | 6 | H_glycine | 8.79 | +18.3 | 10 | -0.120 |  |
| 2026-h2o | 310 | 0.03 | 7 | H_glycine | 8.60 | +16.8 | 9 | -0.137 | piperazine |
| 2026-h2o | 310 | 0.03 | 8 | H_glycine | 8.44 | +13.2 | 7 | -0.138 |  |
| 2026-h2o | 310 | 0.03 | 9 | H_glycine | 8.33 | +9.9 | 5 | -0.126 |  |
| 2026-h2o | 323 | 0.03 | 2 | H_glycine | 8.68 | -124.6 | 66 | +0.698 | BTP, DFHBA, TFP, Tris, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 3 | H_glycine | 9.32 | +10.2 | 5 | -0.063 |  |
| 2026-h2o | 323 | 0.03 | 4 | H_glycine | 8.92 | +18.0 | 9 | -0.093 |  |
| 2026-h2o | 323 | 0.03 | 5 | H_glycine | 8.85 | +19.3 | 10 | -0.100 |  |
| 2026-h2o | 323 | 0.03 | 6 | H_glycine | 8.65 | +20.0 | 11 | -0.114 | chloroacetate |
| 2026-h2o | 323 | 0.03 | 7 | H_glycine | 8.52 | +18.8 | 10 | -0.120 |  |
| 2026-h2o | 323 | 0.03 | 8 | H_glycine | 8.38 | +16.3 | 9 | -0.123 |  |
| 2026-h2o | 323 | 0.03 | 9 | H_glycine | 8.28 | +14.1 | 7 | -0.122 |  |
| 2026-h2o | 323 | 0.03 | 10 | H_glycine | 8.12 | +10.4 | 5 | -0.116 |  |
| 2026-h2o | 323 | 0.18 | 37 | H_glycine | 8.74 | +11.3 | 6 | -0.062 |  |
| 2026-h2o | 323 | 0.33 | 67 | H_glycine | 9.19 | -9.6 | 5 | +0.045 |  |
| 2026-h2o | 323 | 0.33 | 68 | H_glycine | 8.85 | +10.3 | 5 | -0.056 |  |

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

### Imidazole (imidazole)

![imidazole](plots/imidazole.png)
![pKa-imidazole](plots/pKa-imidazole.png)
![shifts-imidazole](plots/shifts-imidazole.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | H_imidazole_H2 | 9.70 | +14.8 | 11 |  | BTP, DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 283 | 0.03 | 2 | H_imidazole_H4H5 | 9.70 | +6.0 | 6 |  | BTP, DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 2 | H_imidazole_H2 | 9.22 | +11.0 | 8 |  | BTP, DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 2 | H_imidazole_H4H5 | 9.22 | +5.6 | 6 |  | BTP, DFHBA, TFP, Tris, bAla, glycine, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_imidazole_H2 | 8.84 | +7.6 | 6 |  | BTP, DFHBA, TFP, Tris, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.33 | 87 | H_imidazole_H2 | 5.05 | +7.3 | 5 |  | BTP, acetate, bAla, cacodylate, maleate, piperazine, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_imidazole_H2", samples = [2], reason = "..." },
  { label = "H_imidazole_H4H5", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_imidazole_H2", samples = [2], reason = "..." },
  { label = "H_imidazole_H4H5", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_imidazole_H2", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_imidazole_H2", samples = [87], reason = "..." },
```

</details>

### Maleate (maleate)

![maleate](plots/maleate.png)
![pKa-maleate](plots/pKa-maleate.png)
![shifts-maleate](plots/shifts-maleate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.33 | 82 | H_maleate | 6.14 | +5.8 | 6 | -0.032 | phosphate |
| 2026-h2o | 298 | 0.18 | 50 | H_maleate | 6.06 | -8.4 | 8 | +0.043 | phosphate |
| 2026-h2o | 310 | 0.18 | 50 | H_maleate | 6.03 | -7.9 | 8 | +0.039 | phosphate |
| 2026-h2o | 310 | 0.33 | 82 | H_maleate | 6.04 | +6.1 | 6 | -0.030 | phosphate |
| 2026-h2o | 323 | 0.18 | 50 | H_maleate | 6.01 | -9.8 | 10 | +0.047 | phosphate |
| 2026-h2o | 323 | 0.33 | 81 | H_maleate | 6.28 | -8.0 | 8 | +0.043 | phosphate |
| 2026-h2o | 323 | 0.33 | 82 | H_maleate | 6.04 | +9.1 | 9 | -0.044 | BTP, TFP, phosphate |
| 2026-h2o | 323 | 0.33 | 87 | H_maleate | 5.05 | +9.8 | 10 | -0.126 | BTP, acetate, bAla, cacodylate, imidazole, piperazine, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_maleate", samples = [82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_maleate", samples = [50], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_maleate", samples = [50], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_maleate", samples = [82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.18 M
  { label = "H_maleate", samples = [50], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "H_maleate", samples = [81, 82, 87], reason = "..." },
```

</details>

### 2-Methylimidazole (metimid)

![metimid](plots/metimid.png)
![pKa-metimid](plots/pKa-metimid.png)
![shifts-metimid](plots/shifts-metimid.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 8 | H_metimid_CH3 | 8.70 | +5.6 | 6 | -0.044 | BTP |
| 2026-h2o | 283 | 0.03 | 2 | H_metimid_H4H5 | 9.70 | +33.1 | 33 | -1.112 | BTP, DFHBA, TFP, Tris, bAla, glycine, imidazole, piperazine |
| 2026-h2o | 283 | 0.18 | 56 | H_metimid_CH3 | 4.54 | -7.5 | 8 |  | BTP, bAla, formate, succinate |
| 2026-h2o | 298 | 0.03 | 2 | H_metimid_H4H5 | 9.22 | +19.8 | 20 | -0.520 | BTP, DFHBA, TFP, Tris, bAla, glycine, imidazole, piperazine |
| 2026-h2o | 298 | 0.18 | 45 | H_metimid_CH3 | 7.49 | +15.9 | 16 | -0.170 |  |
| 2026-h2o | 310 | 0.03 | 2 | H_metimid_CH3 | 8.84 | -7.8 | 8 | +0.197 | BTP, DFHBA, TFP, Tris, glycine, imidazole, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_metimid_H4H5 | 8.84 | +12.1 | 12 | -0.256 | BTP, DFHBA, TFP, Tris, glycine, imidazole, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_metimid_CH3 | 8.68 | -6.4 | 6 | +0.204 | BTP, DFHBA, TFP, Tris, glycine, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_metimid_H4H5 | 8.68 | +8.3 | 8 | -0.221 | BTP, DFHBA, TFP, Tris, glycine, piperazine |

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
| 2026-h2o | 283 | 0.03 | 14 | P_phosphate | 7.40 | +36.7 | 7 | +0.031 | BTP |
| 2026-h2o | 283 | 0.18 | 48 | P_phosphate | 6.73 | -54.8 | 10 | -0.041 | BTP, TFP, bAla |
| 2026-h2o | 283 | 0.18 | 49 | P_phosphate | 6.46 | -36.8 | 7 | -0.033 | BTP, TFP, bAla |
| 2026-h2o | 283 | 0.33 | 82 | P_phosphate | 6.14 | -45.7 | 8 | -0.060 | maleate |
| 2026-h2o | 298 | 0.18 | 50 | P_phosphate | 6.06 | +35.2 | 6 | +0.048 | maleate |
| 2026-h2o | 298 | 0.33 | 82 | P_phosphate | 6.06 | -45.2 | 8 | -0.058 | cyanoacetate |
| 2026-h2o | 310 | 0.18 | 48 | P_phosphate | 6.62 | -44.8 | 8 | -0.031 |  |
| 2026-h2o | 310 | 0.18 | 50 | P_phosphate | 6.03 | +36.4 | 7 | +0.048 | maleate |
| 2026-h2o | 310 | 0.33 | 82 | P_phosphate | 6.04 | -45.6 | 8 | -0.056 | maleate |
| 2026-h2o | 323 | 0.18 | 50 | P_phosphate | 6.01 | +50.7 | 9 | +0.067 | maleate |
| 2026-h2o | 323 | 0.33 | 81 | P_phosphate | 6.28 | +39.8 | 7 | +0.034 | maleate |
| 2026-h2o | 323 | 0.33 | 82 | P_phosphate | 6.04 | -50.9 | 9 | -0.060 | BTP, TFP, maleate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "P_phosphate", samples = [14], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "P_phosphate", samples = [48, 49], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "P_phosphate", samples = [82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "P_phosphate", samples = [50], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "P_phosphate", samples = [82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.18 M
  { label = "P_phosphate", samples = [48, 50], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "P_phosphate", samples = [82], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.18 M
  { label = "P_phosphate", samples = [50], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.33 M
  { label = "P_phosphate", samples = [81, 82], reason = "..." },
```

</details>

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2026-h2o | 283 | 0.03 | 2 | H_piperazine | 9.70 | +49.2 | 24 | -0.361 | BTP, DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid |
| 2026-h2o | 298 | 0.03 | 2 | H_piperazine | 9.22 | +34.1 | 16 | -0.266 | BTP, DFHBA, TFP, Tris, bAla, glycine, imidazole, metimid |
| 2026-h2o | 310 | 0.03 | 2 | H_piperazine | 8.84 | +20.7 | 10 | -0.182 | BTP, DFHBA, TFP, Tris, glycine, imidazole, metimid |
| 2026-h2o | 310 | 0.03 | 7 | H_piperazine | 8.60 | -12.7 | 6 | +0.165 | glycine |
| 2026-h2o | 323 | 0.03 | 2 | H_piperazine | 8.68 | +21.5 | 10 | -0.160 | BTP, DFHBA, TFP, Tris, glycine, metimid |
| 2026-h2o | 323 | 0.33 | 87 | H_piperazine | 5.05 | -21.8 | 10 | +0.101 | BTP, acetate, bAla, cacodylate, imidazole, maleate, succinate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_piperazine", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_piperazine", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_piperazine", samples = [2, 7], reason = "..." },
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
| 2026-h2o | 283 | 0.18 | 56 | H_succinate | 4.54 | -5.4 | 5 | +0.047 | BTP, bAla, formate, metimid |
| 2026-h2o | 283 | 0.18 | 57 | H_succinate | 4.41 | -5.2 | 5 | +0.047 | BTP, bAla, formate |
| 2026-h2o | 298 | 0.03 | 26 | H_succinate | 3.97 | +10.2 | 10 | -0.121 | DFHBA, acetate, bAla, chloroacetate, formate |
| 2026-h2o | 298 | 0.18 | 57 | H_succinate | 4.39 | -11.2 | 11 | +0.104 | bAla |
| 2026-h2o | 323 | 0.33 | 87 | H_succinate | 5.05 | +14.5 | 14 | -0.119 | BTP, acetate, bAla, cacodylate, imidazole, maleate, piperazine |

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
| 2026-h2o | 283 | 0.03 | 2 | F_TFP_para | 9.70 | +111.4 | 6 |  | BTP, DFHBA, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 283 | 0.18 | 47 | F_TFP_para | 7.01 | +238.2 | 13 | -0.046 | BTP |
| 2026-h2o | 283 | 0.18 | 48 | F_TFP_para | 6.73 | +195.5 | 10 | -0.049 | BTP, bAla, phosphate |
| 2026-h2o | 283 | 0.18 | 49 | F_TFP_para | 6.46 | +143.1 | 8 | -0.054 | BTP, bAla, phosphate |
| 2026-h2o | 298 | 0.03 | 2 | F_TFP_para | 9.22 | +111.7 | 6 |  | BTP, DFHBA, Tris, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 12 | F_TFP_para | 7.84 | -115.4 | 6 | +0.033 |  |
| 2026-h2o | 298 | 0.03 | 13 | F_TFP_para | 7.61 | -142.7 | 8 | +0.031 |  |
| 2026-h2o | 310 | 0.03 | 2 | F_TFP_para | 8.84 | +108.6 | 6 |  | BTP, DFHBA, Tris, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | F_TFP_para | 8.68 | +113.2 | 6 |  | BTP, DFHBA, Tris, glycine, metimid, piperazine |
| 2026-h2o | 323 | 0.33 | 77 | F_TFP_para | 7.39 | -355.7 | 19 | +0.071 |  |
| 2026-h2o | 323 | 0.33 | 82 | F_TFP_para | 6.04 | +110.9 | 6 | -0.050 | BTP, maleate, phosphate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "F_TFP_para", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_TFP_para", samples = [47, 48, 49], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "F_TFP_para", samples = [2, 12, 13], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "F_TFP_para", samples = [2], reason = "..." },
# data/datasets/2026-h2o/dataset.toml, block 323 K, 0.03 M
  { label = "F_TFP_para", samples = [2], reason = "..." },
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
| 2026-h2o | 283 | 0.03 | 2 | H_Tris | 9.70 | +36.3 | 36 | -1.011 | BTP, DFHBA, TFP, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 298 | 0.03 | 2 | H_Tris | 9.22 | +19.0 | 19 | -0.480 | BTP, DFHBA, TFP, bAla, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 310 | 0.03 | 2 | H_Tris | 8.84 | +10.6 | 11 | -0.234 | BTP, DFHBA, TFP, glycine, imidazole, metimid, piperazine |
| 2026-h2o | 323 | 0.03 | 2 | H_Tris | 8.68 | +7.3 | 7 | -0.212 | BTP, DFHBA, TFP, glycine, metimid, piperazine |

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
