# Calibration: D2O, 2025-mitala-d2o alone

Anchor: phosphate pKa 2 (source: TODO).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-d2o 283 K 0.03 M | 604 | 6 | 0.011 |
| 2025-mitala-d2o 298 K 0.03 M | 608 | 7 | 0.010 |
| 2025-mitala-d2o 310 K 0.03 M | 605 | 4 | 0.011 |
| 2025-mitala-d2o 320 K 0.03 M | 607 | 8 | 0.012 |
| 2025-mitala-d2o 283 K 0.18 M | 588 | 18 | 0.013 |
| 2025-mitala-d2o 298 K 0.18 M | 590 | 11 | 0.012 |
| 2025-mitala-d2o 310 K 0.18 M | 591 | 10 | 0.011 |
| 2025-mitala-d2o 320 K 0.18 M | 593 | 6 | 0.013 |
| 2025-mitala-d2o 283 K 0.33 M | 586 | 8 | 0.011 |
| 2025-mitala-d2o 298 K 0.33 M | 589 | 3 | 0.011 |
| 2025-mitala-d2o 310 K 0.33 M | 559 | 2 | 0.010 |
| 2025-mitala-d2o 320 K 0.33 M | 559 | 3 | 0.010 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-d2o](plots/pH-2025-mitala-d2o.png)

## Warnings

- maleate pKa 1: set by prior: dCp (the data barely determine these terms).
- phosphate pKa 1: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).
- phosphate pKa 3: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | block gap | |
|---|---|---|---|---|---|---|---|
| acetate | 1 | 4.981 ± 0.004 | 2.265 ± 0.27 | -0.07698 ± 0.034 | 0.3791 ± 0.016 | 0.029 |  |
| ADA | 1 | 3.03 ± 0.013 | -3.902 ± 0.75 | -0.694 ± 0.087 | 0.3952 ± 0.048 | 0.257 |  |
| ADA | 2 | 7.19 ± 0.0024 | 14.54 ± 0.16 | -0.1126 ± 0.02 | 0.2246 ± 0.0094 | 0.064 |  |
| cacodylate | 1 | 2.668 ± 0.026 | -4.199 ± 1.7 | 0.01758 ± 0.15 | -0.1603 ± 0.1 |  |  |
| cacodylate | 2 | 6.452 ± 0.0026 | -0.7266 ± 0.17 | -0.03701 ± 0.022 | 0.4515 ± 0.01 | 0.011 |  |
| DFHBA | 1 | 3.25 ± 0.013 | -5.324 ± 0.87 | -0.3327 ± 0.096 | 0.2767 ± 0.062 | 0.212 |  |
| DFHBA | 2 | 8.603 ± 0.012 | 17.57 ± 0.82 | -0.06968 ± 0.095 | 0.3743 ± 0.057 | 0.028 |  |
| formate | 1 | 3.947 ± 0.0054 | 2.719 ± 0.36 | -0.4665 ± 0.043 | 0.3446 ± 0.022 | 0.049 |  |
| glycine | 1 | 2.878 ± 0.01 | 1.791 ± 0.54 | -0.4546 ± 0.056 | 0.1096 ± 0.034 | 0.297 |  |
| glycine | 2 | 10.03 ± 0.0056 | 46.93 ± 0.35 | -0.1076 ± 0.037 | 0.5502 ± 0.021 | 0.044 |  |
| HEPES | 1 | 3.265 ± 0.006 | 10.27 ± 0.37 | -0.08987 ± 0.041 | 0.6663 ± 0.022 | 0.119 |  |
| HEPES | 2 | 7.814 ± 0.0025 | 22.71 ± 0.16 | -0.01195 ± 0.02 | 0.7403 ± 0.0098 | 0.030 |  |
| imidazole | 1 | 7.172 ± 0.0024 | 39.29 ± 0.16 | -0.08158 ± 0.02 | 0.5109 ± 0.0094 | 0.016 |  |
| maleate | 1 | 2.912 ± 0.031 | -4.331 ± 2.3 | 0.5409 ± 0.19 | 0.3221 ± 0.15 |  | set by prior: dCp |
| maleate | 2 | 6.347 ± 0.0028 | -1.855 ± 0.18 | -0.1015 ± 0.023 | 0.1033 ± 0.011 | 0.011 |  |
| phosphate | 1 | 2.152 ± 0.05 | -8.012 ± 3 | -0.0006582 ± 0.1 | 3.255e-05 ± 0.1 | 0.098 | set by prior: pKa0, dH, dCp, b |
| phosphate | 2 | anchor | | | | | |
| phosphate | 3 | 12.3 ± 0.049 | 15.83 ± 2.9 | -0.03254 ± 0.093 | -0.03312 ± 0.096 | 0.196 | set by prior: pKa0, dH, dCp, b |
| piperazine | 1 | 5.574 ± 0.0027 | 34.55 ± 0.17 | 0.05451 ± 0.022 | 0.7534 ± 0.01 | 0.034 |  |
| piperazine | 2 | 9.993 ± 0.0063 | 45.22 ± 0.41 | -0.04666 ± 0.039 | 0.7474 ± 0.027 | 0.042 |  |
| TFP | 1 | 7.451 ± 0.0029 | 14.91 ± 0.19 | 0.08036 ± 0.025 | 0.3449 ± 0.012 | 0.023 |  |
| Tris | 1 | 8.34 ± 0.003 | 51.06 ± 0.21 | -0.1395 ± 0.026 | 0.436 ± 0.012 | 0.018 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals. Block gap: the largest difference (pH units) between the joint fit and a block fitted on its own, over the blocks that determine the site to better than 0.05.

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
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_cacodylate | 7.18 | -6.0 | 5 | +0.054 | imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_cacodylate | 6.93 | -10.5 | 9 | +0.065 | imidazole, phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.33 | 80 | H_cacodylate | 6.13 | +6.7 | 6 | -0.034 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_cacodylate | 6.85 | -7.6 | 6 | +0.043 | TFP, imidazole, phosphate |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_cacodylate | 6.60 | -8.5 | 7 | +0.039 | maleate, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_cacodylate", samples = [45, 46], reason = "..." },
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
| 2025-mitala-d2o | 283 | 0.18 | 58 | F_DFHBA | 3.56 | -57.3 | 6 | +0.040 | HEPES |
| 2025-mitala-d2o | 283 | 0.18 | 60 | F_DFHBA | 1.64 | -62.3 | 6 | +0.302 |  |
| 2025-mitala-d2o | 283 | 0.33 | 89 | F_DFHBA | 3.20 | +68.6 | 7 | -0.039 | HEPES |
| 2025-mitala-d2o | 283 | 0.33 | 90 | F_DFHBA | 2.13 | +106.0 | 10 | -0.202 | HEPES |
| 2025-mitala-d2o | 310 | 0.03 | 29 | F_DFHBA | 3.30 | +62.1 | 6 | -0.033 |  |
| 2025-mitala-d2o | 310 | 0.18 | 59 | F_DFHBA | 3.11 | -63.2 | 6 | +0.035 | HEPES |
| 2025-mitala-d2o | 310 | 0.18 | 60 | F_DFHBA | 1.48 | -95.9 | 9 |  | HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 28 | F_DFHBA | 3.66 | -70.6 | 7 | +0.044 | HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 29 | F_DFHBA | 3.34 | +63.4 | 6 | -0.033 |  |
| 2025-mitala-d2o | 320 | 0.03 | 91 | F_DFHBA | 2.35 | +231.4 | 23 | -0.323 | HEPES, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | F_DFHBA | 1.61 | -102.1 | 10 |  | HEPES |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_DFHBA", samples = [58, 60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_DFHBA", samples = [89, 90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.03 M
  { label = "F_DFHBA", samples = [29], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "F_DFHBA", samples = [59, 60], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "F_DFHBA", samples = [28, 29, 91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "F_DFHBA", samples = [60], reason = "..." },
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
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_glycine | 2.35 | +14.9 | 15 | -0.325 | DFHBA, HEPES |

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
| 2025-mitala-d2o | 283 | 0.03 | 27 | H_HEPES_2 | 4.02 | -8.6 | 8 | +0.125 |  |
| 2025-mitala-d2o | 283 | 0.18 | 58 | H_HEPES_2 | 3.56 | +6.7 | 6 | -0.065 | DFHBA |
| 2025-mitala-d2o | 283 | 0.33 | 89 | H_HEPES_2 | 3.20 | +8.9 | 8 | -0.121 | DFHBA |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_2 | 2.13 | +10.8 | 9 |  | DFHBA |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_3 | 2.13 | -11.7 | 12 |  | DFHBA |
| 2025-mitala-d2o | 298 | 0.03 | 29 | H_HEPES_2 | 3.23 | -7.2 | 6 | +0.067 |  |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_HEPES_2 | 2.88 | -10.2 | 9 | +0.125 |  |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_2 | 1.54 | -13.3 | 12 |  |  |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_3 | 1.54 | +9.1 | 9 |  |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_2 | 1.68 | -21.1 | 19 |  |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_3 | 1.68 | +11.5 | 12 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 34 | H_HEPES_2 | 9.60 | +9.4 | 8 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 59 | H_HEPES_2 | 3.11 | -6.5 | 6 | +0.066 | DFHBA |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_2 | 1.48 | -9.0 | 8 |  | DFHBA |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_3 | 1.48 | +8.5 | 9 |  | DFHBA |
| 2025-mitala-d2o | 320 | 0.03 | 28 | H_HEPES_2 | 3.66 | -7.6 | 7 | +0.080 | DFHBA |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_2 | 2.35 | +84.8 | 75 | -1.800 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_3 | 2.35 | -48.5 | 49 | +0.434 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_4 | 2.35 | +8.8 | 9 | -0.213 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_2 | 1.61 | -16.7 | 15 |  | DFHBA |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_3 | 1.61 | +10.7 | 11 |  | DFHBA |
| 2025-mitala-d2o | 320 | 0.33 | 90 | H_HEPES_2 | 2.07 | -7.3 | 6 |  |  |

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
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H2 | 7.18 | -12.9 | 8 | +0.036 | cacodylate, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H2 | 6.93 | -12.6 | 8 | +0.052 | cacodylate, phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 44 | H_imidazole_H4H5 | 7.35 | -5.2 | 5 | +0.031 | phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H4H5 | 7.18 | -5.6 | 6 | +0.041 | cacodylate, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H4H5 | 6.93 | -5.4 | 5 | +0.058 | cacodylate, phosphate, piperazine |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_imidazole_H2 | 6.85 | -11.2 | 7 | +0.030 | TFP, cacodylate, phosphate |
| 2025-mitala-d2o | 298 | 0.33 | 77 | H_imidazole_H2 | 6.79 | +9.2 | 6 | -0.030 |  |
| 2025-mitala-d2o | 310 | 0.03 | 7 | H_imidazole_H2 | 8.62 | -9.7 | 6 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_imidazole_H2 | 6.58 | -42.3 | 26 | +0.116 | ADA |
| 2025-mitala-d2o | 310 | 0.33 | 78 | H_imidazole_H2 | 6.48 | +9.9 | 6 | -0.036 | phosphate |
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
| 2025-mitala-d2o | 283 | 0.18 | 44 | P_phosphate | 7.35 | +51.9 | 6 | +0.039 | imidazole, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 45 | P_phosphate | 7.18 | +64.1 | 8 | +0.045 | cacodylate, imidazole |
| 2025-mitala-d2o | 283 | 0.18 | 46 | P_phosphate | 6.93 | +82.2 | 10 | +0.058 | cacodylate, imidazole, piperazine |
| 2025-mitala-d2o | 298 | 0.18 | 44 | P_phosphate | 7.25 | +43.8 | 5 | +0.031 |  |
| 2025-mitala-d2o | 298 | 0.18 | 45 | P_phosphate | 7.09 | +52.6 | 6 | +0.035 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | P_phosphate | 6.85 | +54.2 | 6 | +0.037 | TFP, cacodylate, imidazole |
| 2025-mitala-d2o | 298 | 0.33 | 78 | P_phosphate | 6.53 | -43.7 | 5 | -0.035 |  |
| 2025-mitala-d2o | 298 | 0.33 | 79 | P_phosphate | 6.30 | -42.1 | 5 | -0.046 |  |
| 2025-mitala-d2o | 310 | 0.33 | 78 | P_phosphate | 6.48 | -42.3 | 5 | -0.034 | imidazole |
| 2025-mitala-d2o | 320 | 0.18 | 46 | P_phosphate | 6.78 | +47.7 | 6 | +0.031 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "P_phosphate", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "P_phosphate", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "P_phosphate", samples = [78, 79], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "P_phosphate", samples = [78], reason = "..." },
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
| 2025-mitala-d2o | 283 | 0.03 | 14 | H_piperazine | 7.45 | +6.7 | 6 | -0.141 |  |
| 2025-mitala-d2o | 283 | 0.03 | 15 | H_piperazine | 7.23 | +9.8 | 8 | -0.134 |  |
| 2025-mitala-d2o | 283 | 0.03 | 16 | H_piperazine | 6.98 | +11.1 | 9 | -0.096 |  |
| 2025-mitala-d2o | 283 | 0.03 | 17 | H_piperazine | 6.73 | +10.9 | 9 | -0.063 |  |
| 2025-mitala-d2o | 283 | 0.03 | 18 | H_piperazine | 6.51 | +10.6 | 9 | -0.047 |  |
| 2025-mitala-d2o | 283 | 0.18 | 44 | H_piperazine | 7.35 | -8.6 | 7 | +0.086 | imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_piperazine | 6.93 | -10.4 | 9 | +0.054 | cacodylate, imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 47 | H_piperazine | 6.71 | -7.5 | 6 | +0.031 |  |
| 2025-mitala-d2o | 283 | 0.18 | 48 | H_piperazine | 6.39 | -11.1 | 9 | +0.040 |  |
| 2025-mitala-d2o | 283 | 0.18 | 49 | H_piperazine | 6.24 | -8.7 | 7 | +0.033 |  |
| 2025-mitala-d2o | 298 | 0.03 | 16 | H_piperazine | 6.88 | +7.2 | 6 | -0.090 |  |
| 2025-mitala-d2o | 298 | 0.03 | 17 | H_piperazine | 6.63 | +7.4 | 6 | -0.059 |  |
| 2025-mitala-d2o | 298 | 0.03 | 18 | H_piperazine | 6.40 | +6.9 | 6 | -0.039 |  |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_piperazine | 6.60 | -8.1 | 7 | +0.040 | cacodylate, maleate |
| 2025-mitala-d2o | 298 | 0.18 | 48 | H_piperazine | 6.30 | -8.1 | 7 | +0.031 |  |
| 2025-mitala-d2o | 298 | 0.18 | 49 | H_piperazine | 6.14 | -8.5 | 7 | +0.031 |  |
| 2025-mitala-d2o | 310 | 0.18 | 48 | H_piperazine | 6.24 | -8.2 | 7 | +0.035 |  |
| 2025-mitala-d2o | 310 | 0.18 | 49 | H_piperazine | 6.09 | -8.1 | 7 | +0.031 |  |
| 2025-mitala-d2o | 320 | 0.18 | 48 | H_piperazine | 6.20 | -6.5 | 5 | +0.033 |  |
| 2025-mitala-d2o | 320 | 0.18 | 49 | H_piperazine | 6.05 | -7.2 | 6 | +0.030 |  |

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
| 2025-mitala-d2o | 283 | 0.33 | 76 | F_TFP_para | 7.07 | +157.0 | 6 | -0.037 |  |
| 2025-mitala-d2o | 283 | 0.33 | 77 | F_TFP_para | 6.90 | +178.1 | 7 | -0.053 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | F_TFP_para | 6.85 | -132.1 | 5 | +0.032 | cacodylate, imidazole, phosphate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_TFP_para", samples = [76, 77], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "F_TFP_para", samples = [46], reason = "..." },
```

</details>

### Tris (Tris)

![Tris](plots/Tris.png)
![pKa-Tris](plots/pKa-Tris.png)
![shifts-Tris](plots/shifts-Tris.png)

No possible outliers.

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
