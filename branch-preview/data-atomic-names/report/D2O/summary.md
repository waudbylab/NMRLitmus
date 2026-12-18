# Calibration: D2O

Anchor: phosphate pKa 2 (source: TODO).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-d2o 283 K 0.03 M | 604 | 6 | 0.011 |
| 2025-mitala-d2o 298 K 0.03 M | 608 | 11 | 0.010 |
| 2025-mitala-d2o 310 K 0.03 M | 605 | 5 | 0.011 |
| 2025-mitala-d2o 320 K 0.03 M | 607 | 10 | 0.012 |
| 2025-mitala-d2o 283 K 0.18 M | 588 | 17 | 0.013 |
| 2025-mitala-d2o 298 K 0.18 M | 590 | 11 | 0.012 |
| 2025-mitala-d2o 310 K 0.18 M | 591 | 11 | 0.011 |
| 2025-mitala-d2o 320 K 0.18 M | 593 | 7 | 0.013 |
| 2025-mitala-d2o 283 K 0.33 M | 586 | 12 | 0.010 |
| 2025-mitala-d2o 298 K 0.33 M | 589 | 2 | 0.011 |
| 2025-mitala-d2o 310 K 0.33 M | 559 | 1 | 0.011 |
| 2025-mitala-d2o 320 K 0.33 M | 559 | 3 | 0.010 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-d2o](plots/pH-2025-mitala-d2o.png)

## Warnings

- phosphate pKa 1: fitted 1.69, far from its rough value 2.15 ± 0.1; usually a sign that something else in the data is wrong.
- phosphate pKa 3: fitted 12.63, far from its rough value 12.3 ± 0.1; usually a sign that something else in the data is wrong.
- cacodylate pKa 1: no single block determines it (best ± 0.37), so only pKa0 is fitted, held by the restraint.
- maleate pKa 1: no single block determines it (best ± 0.15), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 1: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 3: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.982 ± 0.0041 | 2.447 ± 0.28 | -0.1157 ± 0.036 | 0.3625 ± 0.017 |  |
| ADA | 1 | 2.962 ± 0.014 | -3.253 ± 0.76 | -0.9744 ± 0.086 | 0.4533 ± 0.05 |  |
| ADA | 2 | 7.192 ± 0.0025 | 14.66 ± 0.16 | -0.124 ± 0.021 | 0.2061 ± 0.0096 |  |
| cacodylate | 1 | 2.491 ± 0.024 |  |  |  | no single block determines it (best ± 0.37) |
| cacodylate | 2 | 6.455 ± 0.0027 | -0.5699 ± 0.17 | -0.04887 ± 0.023 | 0.4243 ± 0.01 |  |
| DFHBA | 1 | 3.192 ± 0.012 | -5.635 ± 0.75 | -0.5246 ± 0.079 | 0.4023 ± 0.056 |  |
| DFHBA | 2 | 8.604 ± 0.0096 | 17.74 ± 0.66 | -0.0955 ± 0.08 | 0.357 ± 0.045 |  |
| formate | 1 | 3.941 ± 0.0056 | 3.136 ± 0.38 | -0.5534 ± 0.045 | 0.3272 ± 0.022 |  |
| glycine | 1 | 2.789 ± 0.012 | 1.525 ± 0.51 | -0.6541 ± 0.056 | 0.3119 ± 0.033 |  |
| glycine | 2 | 10.03 ± 0.0052 | 47.24 ± 0.35 | -0.08887 ± 0.039 | 0.5193 ± 0.019 |  |
| HEPES | 1 | 3.238 ± 0.0064 | 10.75 ± 0.37 | -0.1503 ± 0.042 | 0.7248 ± 0.023 |  |
| HEPES | 2 | 7.816 ± 0.0026 | 22.87 ± 0.17 | -0.02208 ± 0.022 | 0.7222 ± 0.01 |  |
| imidazole | 1 | 7.174 ± 0.0025 | 39.41 ± 0.16 | -0.09264 ± 0.021 | 0.4934 ± 0.0096 |  |
| maleate | 1 | 2.876 ± 0.024 |  |  |  | no single block determines it (best ± 0.15) |
| maleate | 2 | 6.349 ± 0.0028 | -1.65 ± 0.18 | -0.1141 ± 0.024 | 0.0857 ± 0.011 |  |
| phosphate | 1 | 1.694 ± 0.096 |  |  |  | no single block determines it (best ± 0.10) |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.63 ± 0.089 |  |  |  | no single block determines it (best ± 0.10) |
| piperazine | 1 | 5.576 ± 0.0028 | 34.63 ± 0.17 | 0.03827 ± 0.023 | 0.738 ± 0.011 |  |
| piperazine | 2 | 9.997 ± 0.0058 | 45.77 ± 0.4 | -0.02272 ± 0.041 | 0.6964 ± 0.022 |  |
| TFP | 1 | 7.451 ± 0.0029 | 15.13 ± 0.19 | 0.02544 ± 0.025 | 0.3272 ± 0.011 |  |
| Tris | 1 | 8.343 ± 0.0032 | 51.18 ± 0.22 | -0.1461 ± 0.027 | 0.4178 ± 0.012 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

No possible outliers.

### ADA (N-(2-Acetamido)iminodiacetic acid) (ADA)

![ADA](plots/ADA.png)
![pKa-ADA](plots/pKa-ADA.png)
![shifts-ADA](plots/shifts-ADA.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_ADA_1 | 6.58 | +22.0 | 6 | -0.049 | imidazole |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_ADA_1", samples = [47], reason = "..." },
```

</details>

### Cacodylate (cacodylate)

![cacodylate](plots/cacodylate.png)
![pKa-cacodylate](plots/pKa-cacodylate.png)
![shifts-cacodylate](plots/shifts-cacodylate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_cacodylate | 6.93 | -10.5 | 8 | +0.065 | imidazole, phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.33 | 80 | H_cacodylate | 6.13 | +6.7 | 5 | -0.034 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_cacodylate | 6.85 | -7.5 | 6 | +0.042 | imidazole, phosphate |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_cacodylate | 6.60 | -8.4 | 6 | +0.039 | maleate, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_cacodylate", samples = [46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_cacodylate", samples = [80], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_cacodylate", samples = [46, 47], reason = "..." },
```

</details>

### 2,6-Difluoro-4-hydroxybenzoate (DFHBA)

![DFHBA](plots/DFHBA.png)
![pKa-DFHBA](plots/pKa-DFHBA.png)
![shifts-DFHBA](plots/shifts-DFHBA.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 58 | F_DFHBA | 3.58 | -57.7 | 6 | +0.039 | HEPES |
| 2025-mitala-d2o | 283 | 0.33 | 89 | F_DFHBA | 3.20 | +53.7 | 5 | -0.030 | HEPES, formate |
| 2025-mitala-d2o | 283 | 0.33 | 90 | F_DFHBA | 2.16 | +81.6 | 8 | -0.143 | HEPES, formate |
| 2025-mitala-d2o | 310 | 0.18 | 60 | F_DFHBA | 2.07 | -61.2 | 6 | +0.121 | HEPES, formate |
| 2025-mitala-d2o | 320 | 0.03 | 27 | F_DFHBA | 3.97 | -52.9 | 5 | +0.046 |  |
| 2025-mitala-d2o | 320 | 0.03 | 28 | F_DFHBA | 3.68 | -78.3 | 8 | +0.047 | HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 91 | F_DFHBA | 2.57 | +188.6 | 19 | -0.160 | HEPES, formate, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | F_DFHBA | 2.09 | -60.5 | 6 | +0.132 | HEPES |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_DFHBA", samples = [58], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_DFHBA", samples = [89, 90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "F_DFHBA", samples = [60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "F_DFHBA", samples = [27, 28, 91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "F_DFHBA", samples = [60], reason = "..." },
```

</details>

### Formate (formate)

![formate](plots/formate.png)
![pKa-formate](plots/pKa-formate.png)
![shifts-formate](plots/shifts-formate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.33 | 89 | H_formate | 3.20 | -2.3 | 6 | -0.041 | DFHBA, HEPES |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_formate | 2.16 | -2.8 | 7 |  | DFHBA, HEPES |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_formate | 2.97 | +2.3 | 6 | +0.049 | HEPES |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_formate | 2.29 | +2.7 | 7 |  | HEPES |
| 2025-mitala-d2o | 298 | 0.18 | 59 | H_formate | 3.14 | +2.0 | 5 | +0.032 |  |
| 2025-mitala-d2o | 298 | 0.18 | 60 | H_formate | 2.17 | +2.1 | 5 |  |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_formate | 2.29 | +2.3 | 6 |  | HEPES |
| 2025-mitala-d2o | 310 | 0.18 | 59 | H_formate | 3.14 | +2.2 | 6 | +0.037 | HEPES |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_formate | 2.07 | +2.6 | 6 |  | DFHBA, HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 29 | H_formate | 3.37 | -4.2 | 11 | -0.051 |  |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_formate | 2.57 | -3.2 | 8 | -0.163 | DFHBA, HEPES, glycine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_formate", samples = [89, 90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_formate", samples = [30, 91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_formate", samples = [59, 60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_formate", samples = [91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_formate", samples = [59, 60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "H_formate", samples = [29, 91], reason = "..." },
```

</details>

### Glycine (glycine)

![glycine](plots/glycine.png)
![pKa-glycine](plots/pKa-glycine.png)
![shifts-glycine](plots/shifts-glycine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_glycine | 2.57 | +12.3 | 14 | -0.164 | DFHBA, HEPES, formate |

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
| 2025-mitala-d2o | 283 | 0.03 | 27 | H_HEPES_2 | 4.05 | -8.7 | 7 | +0.124 |  |
| 2025-mitala-d2o | 283 | 0.18 | 58 | H_HEPES_2 | 3.58 | +6.6 | 5 | -0.062 | DFHBA |
| 2025-mitala-d2o | 283 | 0.18 | 37 | H_HEPES_4 | 9.17 | +4.6 | 11 |  |  |
| 2025-mitala-d2o | 283 | 0.33 | 89 | H_HEPES_2 | 3.20 | +9.4 | 8 | -0.129 | DFHBA, formate |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_2 | 2.16 | +11.9 | 10 |  | DFHBA, formate |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_3 | 2.16 | -9.5 | 17 | +0.230 | DFHBA, formate |
| 2025-mitala-d2o | 298 | 0.03 | 29 | H_HEPES_2 | 3.28 | -7.1 | 6 | +0.062 |  |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_HEPES_2 | 2.97 | -10.1 | 8 | +0.103 | formate |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_2 | 2.29 | -13.2 | 10 |  | formate |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_3 | 2.29 | +8.9 | 15 | -0.086 | formate |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_HEPES_4 | 2.97 | -3.6 | 9 | +0.035 | formate |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_4 | 2.29 | -2.8 | 7 | +0.075 | formate |
| 2025-mitala-d2o | 298 | 0.33 | 90 | H_HEPES_3 | 2.02 | -3.1 | 5 |  |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_2 | 2.29 | -19.4 | 15 | +0.461 | formate |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_3 | 2.29 | +12.2 | 21 | -0.110 | formate |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_4 | 2.29 | -3.7 | 9 | +0.093 | formate |
| 2025-mitala-d2o | 310 | 0.18 | 34 | H_HEPES_2 | 9.60 | +9.4 | 7 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 59 | H_HEPES_2 | 3.14 | -6.5 | 5 | +0.062 | formate |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_2 | 2.07 | -9.1 | 7 |  | DFHBA, formate |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_3 | 2.07 | +7.9 | 14 | -0.148 | DFHBA, formate |
| 2025-mitala-d2o | 320 | 0.03 | 28 | H_HEPES_2 | 3.68 | -7.0 | 6 | +0.072 | DFHBA |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_2 | 2.57 | +87.3 | 70 | -1.173 | DFHBA, formate, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_3 | 2.57 | -48.1 | 83 | +0.268 | DFHBA, formate, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_4 | 2.57 | +9.2 | 23 | -0.140 | DFHBA, formate, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_2 | 2.09 | -16.3 | 13 |  | DFHBA |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_3 | 2.09 | +10.4 | 18 | -0.180 | DFHBA |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_4 | 2.09 | -2.2 | 5 | +0.104 | DFHBA |
| 2025-mitala-d2o | 320 | 0.33 | 90 | H_HEPES_2 | 1.96 | -8.0 | 6 |  |  |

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
  { label = "H_HEPES_4", samples = [30, 91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_HEPES_3", samples = [90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_HEPES_2", samples = [91], reason = "..." },
  { label = "H_HEPES_3", samples = [91], reason = "..." },
  { label = "H_HEPES_4", samples = [91], reason = "..." },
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
  { label = "H_HEPES_4", samples = [60], reason = "..." },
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
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H2 | 7.18 | -12.8 | 8 | +0.036 | phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H2 | 6.93 | -12.6 | 8 | +0.052 | cacodylate, phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 44 | H_imidazole_H4H5 | 7.35 | -5.2 | 6 | +0.031 | phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H4H5 | 7.18 | -5.6 | 6 | +0.041 | phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H4H5 | 6.93 | -5.3 | 6 | +0.058 | cacodylate, phosphate, piperazine |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_imidazole_H2 | 6.85 | -11.2 | 7 | +0.030 | cacodylate, phosphate |
| 2025-mitala-d2o | 298 | 0.33 | 77 | H_imidazole_H2 | 6.78 | +9.1 | 5 | -0.030 |  |
| 2025-mitala-d2o | 310 | 0.03 | 7 | H_imidazole_H2 | 8.62 | -9.7 | 6 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_imidazole_H2 | 6.58 | -42.3 | 25 | +0.116 | ADA |
| 2025-mitala-d2o | 310 | 0.33 | 78 | H_imidazole_H2 | 6.47 | +9.9 | 6 | -0.036 |  |
| 2025-mitala-d2o | 320 | 0.33 | 78 | H_imidazole_H2 | 6.44 | +11.4 | 7 | -0.032 |  |
| 2025-mitala-d2o | 320 | 0.33 | 79 | H_imidazole_H2 | 6.20 | +10.0 | 6 | -0.041 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_imidazole_H2", samples = [45, 46], reason = "..." },
  { label = "H_imidazole_H4H5", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_imidazole_H2", samples = [46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_imidazole_H2", samples = [77], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_imidazole_H2", samples = [7], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_imidazole_H2", samples = [47], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_imidazole_H2", samples = [78], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "H_imidazole_H2", samples = [78, 79], reason = "..." },
```

</details>

### Maleate (maleate)

![maleate](plots/maleate.png)
![pKa-maleate](plots/pKa-maleate.png)
![shifts-maleate](plots/shifts-maleate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_maleate | 6.60 | -5.3 | 5 | +0.043 | cacodylate, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_maleate", samples = [47], reason = "..." },
```

</details>

### Phosphate (phosphate)

![phosphate](plots/phosphate.png)
![pKa-phosphate](plots/pKa-phosphate.png)
![shifts-phosphate](plots/shifts-phosphate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 44 | P_phosphate | 7.35 | +50.8 | 5 | +0.039 | imidazole, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 45 | P_phosphate | 7.18 | +62.6 | 7 | +0.044 | imidazole |
| 2025-mitala-d2o | 283 | 0.18 | 46 | P_phosphate | 6.93 | +80.3 | 9 | +0.057 | cacodylate, imidazole, piperazine |
| 2025-mitala-d2o | 298 | 0.18 | 45 | P_phosphate | 7.09 | +53.4 | 6 | +0.035 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | P_phosphate | 6.85 | +55.1 | 6 | +0.037 | cacodylate, imidazole |
| 2025-mitala-d2o | 320 | 0.18 | 46 | P_phosphate | 6.78 | +48.5 | 5 | +0.031 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "P_phosphate", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "P_phosphate", samples = [45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "P_phosphate", samples = [46], reason = "..." },
```

</details>

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 14 | H_piperazine | 7.45 | +6.6 | 5 | -0.140 |  |
| 2025-mitala-d2o | 283 | 0.03 | 15 | H_piperazine | 7.24 | +9.8 | 8 | -0.134 |  |
| 2025-mitala-d2o | 283 | 0.03 | 16 | H_piperazine | 6.99 | +11.1 | 9 | -0.095 |  |
| 2025-mitala-d2o | 283 | 0.03 | 17 | H_piperazine | 6.73 | +10.9 | 9 | -0.063 |  |
| 2025-mitala-d2o | 283 | 0.03 | 18 | H_piperazine | 6.52 | +10.6 | 9 | -0.047 |  |
| 2025-mitala-d2o | 283 | 0.18 | 44 | H_piperazine | 7.35 | -8.6 | 7 | +0.086 | imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_piperazine | 6.93 | -10.4 | 8 | +0.054 | cacodylate, imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 47 | H_piperazine | 6.71 | -7.5 | 6 | +0.031 |  |
| 2025-mitala-d2o | 283 | 0.18 | 48 | H_piperazine | 6.39 | -11.0 | 9 | +0.040 |  |
| 2025-mitala-d2o | 283 | 0.18 | 49 | H_piperazine | 6.24 | -8.7 | 7 | +0.032 |  |
| 2025-mitala-d2o | 298 | 0.03 | 16 | H_piperazine | 6.88 | +7.2 | 6 | -0.090 |  |
| 2025-mitala-d2o | 298 | 0.03 | 17 | H_piperazine | 6.63 | +7.4 | 6 | -0.059 |  |
| 2025-mitala-d2o | 298 | 0.03 | 18 | H_piperazine | 6.41 | +6.9 | 6 | -0.039 |  |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_piperazine | 6.60 | -8.0 | 6 | +0.040 | cacodylate, maleate |
| 2025-mitala-d2o | 298 | 0.18 | 48 | H_piperazine | 6.30 | -8.1 | 7 | +0.031 |  |
| 2025-mitala-d2o | 298 | 0.18 | 49 | H_piperazine | 6.14 | -8.4 | 7 | +0.031 |  |
| 2025-mitala-d2o | 310 | 0.18 | 48 | H_piperazine | 6.23 | -8.2 | 7 | +0.035 |  |
| 2025-mitala-d2o | 310 | 0.18 | 49 | H_piperazine | 6.08 | -8.1 | 7 | +0.031 |  |
| 2025-mitala-d2o | 320 | 0.18 | 48 | H_piperazine | 6.20 | -6.6 | 5 | +0.033 |  |
| 2025-mitala-d2o | 320 | 0.18 | 49 | H_piperazine | 6.05 | -7.3 | 6 | +0.031 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_piperazine", samples = [14, 15, 16, 17, 18], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_piperazine", samples = [44, 46, 47, 48, 49], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_piperazine", samples = [16, 17, 18], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_piperazine", samples = [47, 48, 49], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_piperazine", samples = [48, 49], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "H_piperazine", samples = [48, 49], reason = "..." },
```

</details>

### 2,4,6-Trifluorophenol (TFP)

![TFP](plots/TFP.png)
![pKa-TFP](plots/pKa-TFP.png)
![shifts-TFP](plots/shifts-TFP.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.33 | 77 | F_TFP_ortho | 6.89 | +34.9 | 5 | -0.047 |  |
| 2025-mitala-d2o | 283 | 0.33 | 76 | F_TFP_para | 7.06 | +147.1 | 6 | -0.035 |  |
| 2025-mitala-d2o | 283 | 0.33 | 77 | F_TFP_para | 6.89 | +170.2 | 7 | -0.051 |  |
| 2025-mitala-d2o | 283 | 0.33 | 78 | F_TFP_para | 6.63 | +114.9 | 5 | -0.054 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_TFP_ortho", samples = [77], reason = "..." },
  { label = "F_TFP_para", samples = [76, 77, 78], reason = "..." },
```

</details>

### Tris (Tris)

![Tris](plots/Tris.png)
![pKa-Tris](plots/pKa-Tris.png)
![shifts-Tris](plots/shifts-Tris.png)

No possible outliers.

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
