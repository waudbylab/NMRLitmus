# Calibration: D2O

Anchor: phosphate pKa 2 (source: Gary et al. (1964); Partanen and Covington (2005), Parts 1 and 2; phosphate-specific Huckel model adapted to D2O; pH* = pD - 0.41.).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-d2o 283 K 0.03 M | 604 | 7 | 0.011 |
| 2025-mitala-d2o 298 K 0.03 M | 608 | 11 | 0.010 |
| 2025-mitala-d2o 310 K 0.03 M | 605 | 5 | 0.010 |
| 2025-mitala-d2o 320 K 0.03 M | 607 | 10 | 0.012 |
| 2025-mitala-d2o 283 K 0.18 M | 588 | 17 | 0.013 |
| 2025-mitala-d2o 298 K 0.18 M | 590 | 9 | 0.011 |
| 2025-mitala-d2o 310 K 0.18 M | 591 | 11 | 0.011 |
| 2025-mitala-d2o 320 K 0.18 M | 593 | 6 | 0.012 |
| 2025-mitala-d2o 283 K 0.33 M | 586 | 11 | 0.010 |
| 2025-mitala-d2o 298 K 0.33 M | 589 | 2 | 0.011 |
| 2025-mitala-d2o 310 K 0.33 M | 559 | 1 | 0.010 |
| 2025-mitala-d2o 320 K 0.33 M | 559 | 5 | 0.009 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-d2o](plots/pH-2025-mitala-d2o.png)

## Warnings

- phosphate pKa 1: fitted 1.72, far from its rough value 2.15 ± 0.1; usually a sign that something else in the data is wrong.
- phosphate pKa 3: fitted 12.69, far from its rough value 12.3 ± 0.1; usually a sign that something else in the data is wrong.
- cacodylate pKa 1: no single block determines it (best ± 0.36), so only pKa0 is fitted, held by the restraint.
- maleate pKa 1: no single block determines it (best ± 0.15), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 1: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 3: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.983 ± 0.0041 | 2.201 ± 0.28 | -0.08481 ± 0.035 | -0.002665 ± 0.017 |  |
| ADA | 1 | 2.942 ± 0.015 | -4.135 ± 0.8 | -0.9657 ± 0.082 | 0.07888 ± 0.051 |  |
| ADA | 2 | 7.193 ± 0.0024 | 14.49 ± 0.16 | -0.0969 ± 0.021 | -0.1551 ± 0.0095 |  |
| cacodylate | 1 | 2.404 ± 0.026 |  |  |  | no single block determines it (best ± 0.36) |
| cacodylate | 2 | 6.455 ± 0.0027 | -0.7408 ± 0.17 | -0.02152 ± 0.023 | 0.06849 ± 0.01 |  |
| DFHBA | 1 | 3.181 ± 0.012 | -6.149 ± 0.76 | -0.5046 ± 0.077 | 0.02453 ± 0.057 |  |
| DFHBA | 2 | 8.604 ± 0.0095 | 17.58 ± 0.65 | -0.0678 ± 0.079 | -0.002031 ± 0.045 |  |
| formate | 1 | 3.939 ± 0.0055 | 2.797 ± 0.37 | -0.5216 ± 0.044 | -0.03437 ± 0.022 |  |
| glycine | 1 | 2.774 ± 0.012 | 1.043 ± 0.53 | -0.6264 ± 0.054 | -0.07203 ± 0.034 |  |
| glycine | 2 | 10.03 ± 0.0053 | 47.06 ± 0.35 | -0.05823 ± 0.039 | 0.1525 ± 0.019 |  |
| HEPES | 1 | 3.232 ± 0.0064 | 10.47 ± 0.37 | -0.1162 ± 0.041 | 0.3612 ± 0.022 |  |
| HEPES | 2 | 7.817 ± 0.0025 | 22.69 ± 0.16 | 0.005057 ± 0.021 | 0.361 ± 0.0098 |  |
| imidazole | 1 | 7.175 ± 0.0024 | 39.24 ± 0.16 | -0.06558 ± 0.021 | 0.1319 ± 0.0095 |  |
| maleate | 1 | 2.799 ± 0.025 |  |  |  | no single block determines it (best ± 0.15) |
| maleate | 2 | 6.349 ± 0.0028 | -1.835 ± 0.18 | -0.08649 ± 0.024 | -0.2709 ± 0.011 |  |
| phosphate | 1 | 1.717 ± 0.096 |  |  |  | no single block determines it (best ± 0.10) |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.69 ± 0.094 |  |  |  | no single block determines it (best ± 0.10) |
| piperazine | 1 | 5.577 ± 0.0028 | 34.45 ± 0.17 | 0.06525 ± 0.023 | 0.3752 ± 0.011 |  |
| piperazine | 2 | 10 ± 0.006 | 45.6 ± 0.4 | 0.007401 ± 0.04 | 0.3257 ± 0.022 |  |
| TFP | 1 | 7.452 ± 0.0029 | 14.96 ± 0.19 | 0.05257 ± 0.025 | -0.03426 ± 0.011 |  |
| Tris | 1 | 8.344 ± 0.0031 | 51 ± 0.21 | -0.1184 ± 0.027 | 0.05634 ± 0.012 |  |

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
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_ADA_1 | 6.51 | +22.0 | 6 | -0.049 | imidazole |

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
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_cacodylate | 6.86 | -10.5 | 8 | +0.065 | imidazole, phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.33 | 80 | H_cacodylate | 6.01 | +6.7 | 5 | -0.034 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_cacodylate | 6.78 | -7.5 | 6 | +0.043 | imidazole, phosphate |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_cacodylate | 6.53 | -8.5 | 6 | +0.039 | maleate, piperazine |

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
| 2025-mitala-d2o | 283 | 0.18 | 58 | F_DFHBA | 3.52 | -58.6 | 6 | +0.039 | HEPES |
| 2025-mitala-d2o | 283 | 0.33 | 90 | F_DFHBA | 2.23 | +87.0 | 9 | -0.100 | HEPES, formate |
| 2025-mitala-d2o | 310 | 0.18 | 60 | F_DFHBA | 2.13 | -61.5 | 6 | +0.091 | HEPES, formate |
| 2025-mitala-d2o | 320 | 0.03 | 27 | F_DFHBA | 3.96 | -51.7 | 5 | +0.045 |  |
| 2025-mitala-d2o | 320 | 0.03 | 28 | F_DFHBA | 3.67 | -76.5 | 8 | +0.045 | HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 91 | F_DFHBA | 2.58 | +189.3 | 19 | -0.153 | HEPES, formate, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | F_DFHBA | 2.15 | -63.3 | 6 | +0.105 | HEPES |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "F_DFHBA", samples = [58], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_DFHBA", samples = [90], reason = "..." },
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
| 2025-mitala-d2o | 283 | 0.33 | 89 | H_formate | 3.10 | -2.3 | 6 | -0.039 | HEPES |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_formate | 2.23 | -2.7 | 7 |  | DFHBA, HEPES |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_formate | 2.96 | +2.3 | 6 | +0.048 | HEPES |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_formate | 2.32 | +2.6 | 7 | +0.201 | HEPES |
| 2025-mitala-d2o | 298 | 0.18 | 60 | H_formate | 2.21 | +2.0 | 5 |  |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_formate | 2.32 | +2.2 | 6 | +0.173 | HEPES |
| 2025-mitala-d2o | 310 | 0.18 | 59 | H_formate | 3.09 | +2.2 | 6 | +0.035 | HEPES |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_formate | 2.13 | +2.5 | 6 |  | DFHBA, HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 29 | H_formate | 3.36 | -4.2 | 10 | -0.050 |  |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_formate | 2.58 | -3.3 | 8 | -0.158 | DFHBA, HEPES, glycine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_formate", samples = [89, 90], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_formate", samples = [30, 91], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_formate", samples = [60], reason = "..." },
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
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_glycine | 2.58 | +12.5 | 14 | -0.158 | DFHBA, HEPES, formate |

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
| 2025-mitala-d2o | 283 | 0.03 | 27 | H_HEPES_2 | 4.03 | -8.7 | 7 | +0.123 |  |
| 2025-mitala-d2o | 283 | 0.18 | 58 | H_HEPES_2 | 3.52 | +6.6 | 5 | -0.062 | DFHBA |
| 2025-mitala-d2o | 283 | 0.18 | 37 | H_HEPES_4 | 9.11 | +4.6 | 11 |  |  |
| 2025-mitala-d2o | 283 | 0.33 | 89 | H_HEPES_2 | 3.10 | +9.4 | 7 | -0.122 | formate |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_2 | 2.23 | +11.8 | 9 |  | DFHBA, formate |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_3 | 2.23 | -9.8 | 17 | +0.153 | DFHBA, formate |
| 2025-mitala-d2o | 298 | 0.03 | 29 | H_HEPES_2 | 3.27 | -7.2 | 6 | +0.061 |  |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_HEPES_2 | 2.96 | -10.2 | 8 | +0.102 | formate |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_2 | 2.32 | -13.2 | 10 |  | formate |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_3 | 2.32 | +9.0 | 16 | -0.079 | formate |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_HEPES_4 | 2.96 | -3.6 | 9 | +0.035 | formate |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_4 | 2.32 | -2.7 | 7 | +0.066 | formate |
| 2025-mitala-d2o | 298 | 0.33 | 90 | H_HEPES_3 | 2.12 | -3.4 | 6 | +0.058 |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_2 | 2.32 | -19.6 | 16 | +0.424 | formate |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_3 | 2.32 | +12.2 | 21 | -0.100 | formate |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_4 | 2.32 | -3.7 | 9 | +0.084 | formate |
| 2025-mitala-d2o | 310 | 0.18 | 34 | H_HEPES_2 | 9.54 | +9.4 | 7 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 59 | H_HEPES_2 | 3.09 | -6.5 | 5 | +0.060 | formate |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_2 | 2.13 | -9.1 | 7 |  | DFHBA, formate |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_3 | 2.13 | +8.0 | 14 | -0.111 | DFHBA, formate |
| 2025-mitala-d2o | 320 | 0.03 | 28 | H_HEPES_2 | 3.67 | -7.0 | 6 | +0.072 | DFHBA |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_2 | 2.58 | +87.1 | 69 | -1.115 | DFHBA, formate, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_3 | 2.58 | -48.3 | 85 | +0.257 | DFHBA, formate, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_4 | 2.58 | +9.1 | 23 | -0.132 | DFHBA, formate, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_2 | 2.15 | -16.2 | 13 |  | DFHBA |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_3 | 2.15 | +10.6 | 19 | -0.138 | DFHBA |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_4 | 2.15 | -2.1 | 5 | +0.075 | DFHBA |
| 2025-mitala-d2o | 320 | 0.33 | 90 | H_HEPES_2 | 2.08 | -7.8 | 6 |  |  |
| 2025-mitala-d2o | 320 | 0.33 | 90 | H_HEPES_3 | 2.08 | +2.9 | 5 | -0.048 |  |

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
  { label = "H_HEPES_3", samples = [90], reason = "..." },
```

</details>

### Imidazole (imidazole)

![imidazole](plots/imidazole.png)
![pKa-imidazole](plots/pKa-imidazole.png)
![shifts-imidazole](plots/shifts-imidazole.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H2 | 7.11 | -12.9 | 8 | +0.036 | phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H2 | 6.86 | -12.6 | 8 | +0.052 | cacodylate, phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 44 | H_imidazole_H4H5 | 7.29 | -5.2 | 6 | +0.031 | phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H4H5 | 7.11 | -5.6 | 6 | +0.041 | phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H4H5 | 6.86 | -5.4 | 6 | +0.058 | cacodylate, phosphate, piperazine |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_imidazole_H2 | 6.78 | -11.3 | 7 | +0.030 | cacodylate, phosphate |
| 2025-mitala-d2o | 298 | 0.33 | 77 | H_imidazole_H2 | 6.67 | +9.1 | 5 | -0.030 |  |
| 2025-mitala-d2o | 310 | 0.03 | 7 | H_imidazole_H2 | 8.61 | -9.7 | 6 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_imidazole_H2 | 6.51 | -42.3 | 25 | +0.116 | ADA |
| 2025-mitala-d2o | 310 | 0.33 | 78 | H_imidazole_H2 | 6.35 | +9.9 | 6 | -0.036 |  |
| 2025-mitala-d2o | 320 | 0.33 | 78 | H_imidazole_H2 | 6.32 | +11.4 | 7 | -0.033 | TFP |
| 2025-mitala-d2o | 320 | 0.33 | 79 | H_imidazole_H2 | 6.08 | +10.0 | 6 | -0.041 |  |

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
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_maleate | 6.53 | -5.3 | 5 | +0.043 | cacodylate, piperazine |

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
| 2025-mitala-d2o | 283 | 0.03 | 1 | P_phosphate | 11.51 | -49.5 | 6 | -0.110 |  |
| 2025-mitala-d2o | 283 | 0.18 | 44 | P_phosphate | 7.29 | +44.9 | 5 | +0.034 | imidazole, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 45 | P_phosphate | 7.11 | +56.2 | 7 | +0.039 | imidazole |
| 2025-mitala-d2o | 283 | 0.18 | 46 | P_phosphate | 6.86 | +74.0 | 9 | +0.052 | cacodylate, imidazole, piperazine |
| 2025-mitala-d2o | 298 | 0.18 | 46 | P_phosphate | 6.78 | +46.5 | 5 | +0.031 | cacodylate, imidazole |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "P_phosphate", samples = [1], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "P_phosphate", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "P_phosphate", samples = [46], reason = "..." },
```

</details>

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 14 | H_piperazine | 7.44 | +6.6 | 5 | -0.140 |  |
| 2025-mitala-d2o | 283 | 0.03 | 15 | H_piperazine | 7.22 | +9.8 | 8 | -0.134 |  |
| 2025-mitala-d2o | 283 | 0.03 | 16 | H_piperazine | 6.97 | +11.1 | 9 | -0.095 |  |
| 2025-mitala-d2o | 283 | 0.03 | 17 | H_piperazine | 6.72 | +10.9 | 9 | -0.063 |  |
| 2025-mitala-d2o | 283 | 0.03 | 18 | H_piperazine | 6.50 | +10.6 | 8 | -0.047 |  |
| 2025-mitala-d2o | 283 | 0.18 | 44 | H_piperazine | 7.29 | -8.6 | 7 | +0.087 | imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_piperazine | 6.86 | -10.4 | 8 | +0.054 | cacodylate, imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 47 | H_piperazine | 6.64 | -7.5 | 6 | +0.031 |  |
| 2025-mitala-d2o | 283 | 0.18 | 48 | H_piperazine | 6.32 | -11.0 | 9 | +0.040 |  |
| 2025-mitala-d2o | 283 | 0.18 | 49 | H_piperazine | 6.18 | -8.7 | 7 | +0.033 |  |
| 2025-mitala-d2o | 298 | 0.03 | 16 | H_piperazine | 6.87 | +7.2 | 6 | -0.090 |  |
| 2025-mitala-d2o | 298 | 0.03 | 17 | H_piperazine | 6.62 | +7.4 | 6 | -0.058 |  |
| 2025-mitala-d2o | 298 | 0.03 | 18 | H_piperazine | 6.40 | +6.9 | 5 | -0.039 |  |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_piperazine | 6.53 | -8.0 | 6 | +0.040 | cacodylate, maleate |
| 2025-mitala-d2o | 298 | 0.18 | 48 | H_piperazine | 6.23 | -8.1 | 6 | +0.031 |  |
| 2025-mitala-d2o | 298 | 0.18 | 49 | H_piperazine | 6.08 | -8.4 | 7 | +0.031 |  |
| 2025-mitala-d2o | 310 | 0.18 | 48 | H_piperazine | 6.17 | -8.2 | 7 | +0.035 |  |
| 2025-mitala-d2o | 310 | 0.18 | 49 | H_piperazine | 6.02 | -8.1 | 7 | +0.031 |  |
| 2025-mitala-d2o | 320 | 0.18 | 48 | H_piperazine | 6.14 | -6.6 | 5 | +0.033 |  |
| 2025-mitala-d2o | 320 | 0.18 | 49 | H_piperazine | 5.98 | -7.3 | 6 | +0.031 |  |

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
| 2025-mitala-d2o | 283 | 0.33 | 77 | F_TFP_ortho | 6.77 | +34.9 | 5 | -0.047 |  |
| 2025-mitala-d2o | 283 | 0.33 | 76 | F_TFP_para | 6.94 | +147.0 | 7 | -0.035 |  |
| 2025-mitala-d2o | 283 | 0.33 | 77 | F_TFP_para | 6.77 | +170.1 | 8 | -0.051 |  |
| 2025-mitala-d2o | 283 | 0.33 | 78 | F_TFP_para | 6.51 | +114.9 | 5 | -0.054 |  |
| 2025-mitala-d2o | 320 | 0.33 | 78 | F_TFP_para | 6.32 | +113.0 | 5 | -0.038 | imidazole |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_TFP_ortho", samples = [77], reason = "..." },
  { label = "F_TFP_para", samples = [76, 77, 78], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.33 M
  { label = "F_TFP_para", samples = [78], reason = "..." },
```

</details>

### Tris (Tris)

![Tris](plots/Tris.png)
![pKa-Tris](plots/pKa-Tris.png)
![shifts-Tris](plots/shifts-Tris.png)

No possible outliers.

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
