# Calibration: D2O

Anchor: phosphate pKa 2 (source: Gary et al. (1964); Partanen and Covington (2005), Parts 1 and 2; phosphate-specific Huckel model adapted to D2O; pH* = pD - 0.41.).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-d2o 283 K 0.03 M | 604 | 6 | 0.011 |
| 2025-mitala-d2o 298 K 0.03 M | 608 | 7 | 0.010 |
| 2025-mitala-d2o 310 K 0.03 M | 605 | 4 | 0.011 |
| 2025-mitala-d2o 320 K 0.03 M | 607 | 8 | 0.012 |
| 2025-mitala-d2o 283 K 0.18 M | 588 | 18 | 0.013 |
| 2025-mitala-d2o 298 K 0.18 M | 590 | 10 | 0.012 |
| 2025-mitala-d2o 310 K 0.18 M | 591 | 10 | 0.011 |
| 2025-mitala-d2o 320 K 0.18 M | 593 | 5 | 0.013 |
| 2025-mitala-d2o 283 K 0.33 M | 586 | 9 | 0.011 |
| 2025-mitala-d2o 298 K 0.33 M | 589 | 3 | 0.011 |
| 2025-mitala-d2o 310 K 0.33 M | 559 | 1 | 0.009 |
| 2025-mitala-d2o 320 K 0.33 M | 559 | 3 | 0.009 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-d2o](plots/pH-2025-mitala-d2o.png)

## Warnings

- maleate pKa 1: set by prior: dCp (the data barely determine these terms).
- phosphate pKa 1: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).
- phosphate pKa 3: set by prior: pKa0, dH, dCp, b (the data barely determine these terms).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | block gap | |
|---|---|---|---|---|---|---|---|
| acetate | 1 | 4.982 ± 0.004 | 2.152 ± 0.27 | -0.05776 ± 0.034 | 0.01522 ± 0.016 | 0.037 |  |
| ADA | 1 | 3.03 ± 0.013 | -4.014 ± 0.75 | -0.6823 ± 0.086 | 0.03437 ± 0.048 | 0.223 |  |
| ADA | 2 | 7.192 ± 0.0024 | 14.42 ± 0.15 | -0.09164 ± 0.02 | -0.1404 ± 0.0094 | 0.059 |  |
| cacodylate | 1 | 2.665 ± 0.026 | -4.334 ± 1.7 | 0.02521 ± 0.15 | -0.5163 ± 0.1 |  |  |
| cacodylate | 2 | 6.454 ± 0.0026 | -0.8468 ± 0.17 | -0.01617 ± 0.021 | 0.08658 ± 0.01 | 0.009 |  |
| DFHBA | 1 | 3.249 ± 0.013 | -5.447 ± 0.87 | -0.3197 ± 0.096 | -0.08267 ± 0.061 | 0.208 |  |
| DFHBA | 2 | 8.604 ± 0.012 | 17.45 ± 0.82 | -0.05266 ± 0.095 | 0.01213 ± 0.056 | 0.023 |  |
| formate | 1 | 3.948 ± 0.0053 | 2.61 ± 0.36 | -0.4494 ± 0.043 | -0.0176 ± 0.022 | 0.057 |  |
| glycine | 1 | 2.877 ± 0.01 | 1.68 ± 0.54 | -0.4399 ± 0.056 | -0.2514 ± 0.034 | 0.289 |  |
| glycine | 2 | 10.03 ± 0.0056 | 46.81 ± 0.35 | -0.08809 ± 0.037 | 0.1842 ± 0.021 | 0.036 |  |
| HEPES | 1 | 3.266 ± 0.006 | 10.16 ± 0.37 | -0.07245 ± 0.041 | 0.3047 ± 0.022 | 0.124 |  |
| HEPES | 2 | 7.815 ± 0.0025 | 22.6 ± 0.16 | 0.009031 ± 0.02 | 0.3752 ± 0.0097 | 0.022 |  |
| imidazole | 1 | 7.173 ± 0.0024 | 39.17 ± 0.16 | -0.0607 ± 0.02 | 0.1458 ± 0.0094 | 0.017 |  |
| maleate | 1 | 2.909 ± 0.031 | -4.487 ± 2.3 | 0.5464 ± 0.19 | -0.02853 ± 0.15 |  | set by prior: dCp |
| maleate | 2 | 6.348 ± 0.0027 | -1.975 ± 0.18 | -0.08084 ± 0.023 | -0.2615 ± 0.011 | 0.016 |  |
| phosphate | 1 | 2.152 ± 0.05 | -8.001 ± 3 | -0.0005655 ± 0.1 | -0.0004586 ± 0.1 | 0.098 | set by prior: pKa0, dH, dCp, b |
| phosphate | 2 | anchor | | | | | |
| phosphate | 3 | 12.28 ± 0.049 | 15.33 ± 2.8 | -0.02931 ± 0.093 | -0.0646 ± 0.094 | 0.220 | set by prior: pKa0, dH, dCp, b |
| piperazine | 1 | 5.576 ± 0.0027 | 34.43 ± 0.17 | 0.07513 ± 0.021 | 0.3886 ± 0.01 | 0.040 |  |
| piperazine | 2 | 9.994 ± 0.0064 | 45.09 ± 0.41 | -0.02703 ± 0.039 | 0.3782 ± 0.026 | 0.034 |  |
| TFP | 1 | 7.453 ± 0.0029 | 14.79 ± 0.19 | 0.1012 ± 0.025 | -0.02022 ± 0.012 | 0.020 |  |
| Tris | 1 | 8.342 ± 0.003 | 50.94 ± 0.21 | -0.1189 ± 0.025 | 0.07096 ± 0.012 | 0.011 |  |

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
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_ADA_1 | 6.52 | +22.0 | 6 | -0.049 | imidazole |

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
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_cacodylate | 7.11 | -6.0 | 5 | +0.054 | imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_cacodylate | 6.86 | -10.6 | 9 | +0.065 | imidazole, phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.33 | 80 | H_cacodylate | 6.01 | +6.7 | 6 | -0.034 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_cacodylate | 6.78 | -7.6 | 6 | +0.043 | TFP, imidazole, phosphate |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_cacodylate | 6.54 | -8.5 | 7 | +0.039 | maleate, piperazine |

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
| 2025-mitala-d2o | 283 | 0.18 | 58 | F_DFHBA | 3.49 | -57.5 | 6 | +0.040 | HEPES |
| 2025-mitala-d2o | 283 | 0.18 | 60 | F_DFHBA | 1.60 | -62.1 | 6 | +0.281 |  |
| 2025-mitala-d2o | 283 | 0.33 | 89 | F_DFHBA | 3.08 | +67.8 | 7 | -0.039 | HEPES |
| 2025-mitala-d2o | 283 | 0.33 | 90 | F_DFHBA | 2.02 | +106.3 | 11 | -0.197 | HEPES |
| 2025-mitala-d2o | 310 | 0.03 | 29 | F_DFHBA | 3.29 | +62.5 | 6 | -0.033 |  |
| 2025-mitala-d2o | 310 | 0.18 | 59 | F_DFHBA | 3.05 | -63.1 | 6 | +0.034 | HEPES |
| 2025-mitala-d2o | 310 | 0.18 | 60 | F_DFHBA | 1.45 | -95.6 | 10 |  | HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 28 | F_DFHBA | 3.65 | -70.6 | 7 | +0.044 | HEPES |
| 2025-mitala-d2o | 320 | 0.03 | 29 | F_DFHBA | 3.33 | +63.3 | 6 | -0.033 |  |
| 2025-mitala-d2o | 320 | 0.03 | 91 | F_DFHBA | 2.34 | +231.0 | 23 | -0.320 | HEPES, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | F_DFHBA | 1.57 | -101.8 | 10 |  | HEPES |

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
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_glycine | 2.34 | +14.8 | 15 | -0.322 | DFHBA, HEPES |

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
| 2025-mitala-d2o | 283 | 0.03 | 27 | H_HEPES_2 | 4.01 | -8.6 | 8 | +0.125 |  |
| 2025-mitala-d2o | 283 | 0.18 | 58 | H_HEPES_2 | 3.49 | +6.7 | 6 | -0.065 | DFHBA |
| 2025-mitala-d2o | 283 | 0.33 | 89 | H_HEPES_2 | 3.08 | +8.9 | 8 | -0.120 | DFHBA |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_2 | 2.02 | +10.8 | 9 |  | DFHBA |
| 2025-mitala-d2o | 283 | 0.33 | 90 | H_HEPES_3 | 2.02 | -11.7 | 12 | +0.292 | DFHBA |
| 2025-mitala-d2o | 298 | 0.03 | 29 | H_HEPES_2 | 3.23 | -7.2 | 6 | +0.067 |  |
| 2025-mitala-d2o | 298 | 0.03 | 30 | H_HEPES_2 | 2.87 | -10.2 | 9 | +0.125 |  |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_2 | 1.56 | -13.3 | 12 |  |  |
| 2025-mitala-d2o | 298 | 0.03 | 91 | H_HEPES_3 | 1.56 | +9.1 | 9 |  |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_2 | 1.69 | -21.1 | 18 |  |  |
| 2025-mitala-d2o | 310 | 0.03 | 91 | H_HEPES_3 | 1.69 | +11.5 | 12 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 34 | H_HEPES_2 | 9.54 | +9.4 | 8 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 59 | H_HEPES_2 | 3.05 | -6.5 | 6 | +0.065 | DFHBA |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_2 | 1.45 | -9.0 | 8 |  | DFHBA |
| 2025-mitala-d2o | 310 | 0.18 | 60 | H_HEPES_3 | 1.45 | +8.5 | 9 |  | DFHBA |
| 2025-mitala-d2o | 320 | 0.03 | 28 | H_HEPES_2 | 3.65 | -7.6 | 7 | +0.080 | DFHBA |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_2 | 2.34 | +84.8 | 74 | -1.786 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_3 | 2.34 | -48.5 | 49 | +0.431 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.03 | 91 | H_HEPES_4 | 2.34 | +8.8 | 9 | -0.211 | DFHBA, glycine |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_2 | 1.57 | -16.7 | 15 |  | DFHBA |
| 2025-mitala-d2o | 320 | 0.18 | 60 | H_HEPES_3 | 1.57 | +10.7 | 11 |  | DFHBA |
| 2025-mitala-d2o | 320 | 0.33 | 90 | H_HEPES_2 | 1.96 | -7.3 | 6 |  |  |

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
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H2 | 7.11 | -12.9 | 8 | +0.036 | cacodylate, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H2 | 6.86 | -12.6 | 8 | +0.052 | cacodylate, phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 44 | H_imidazole_H4H5 | 7.29 | -5.2 | 5 | +0.031 | phosphate, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 45 | H_imidazole_H4H5 | 7.11 | -5.6 | 6 | +0.041 | cacodylate, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_imidazole_H4H5 | 6.86 | -5.4 | 5 | +0.058 | cacodylate, phosphate, piperazine |
| 2025-mitala-d2o | 298 | 0.18 | 46 | H_imidazole_H2 | 6.78 | -11.3 | 7 | +0.030 | TFP, cacodylate, phosphate |
| 2025-mitala-d2o | 298 | 0.33 | 77 | H_imidazole_H2 | 6.67 | +9.2 | 6 | -0.030 |  |
| 2025-mitala-d2o | 310 | 0.03 | 7 | H_imidazole_H2 | 8.61 | -9.7 | 6 |  |  |
| 2025-mitala-d2o | 310 | 0.18 | 47 | H_imidazole_H2 | 6.52 | -42.3 | 26 | +0.116 | ADA |
| 2025-mitala-d2o | 310 | 0.33 | 78 | H_imidazole_H2 | 6.36 | +9.9 | 6 | -0.036 |  |
| 2025-mitala-d2o | 320 | 0.33 | 78 | H_imidazole_H2 | 6.32 | +11.4 | 7 | -0.033 |  |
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
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_maleate | 6.54 | -5.3 | 5 | +0.043 | cacodylate, piperazine |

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
| 2025-mitala-d2o | 283 | 0.18 | 44 | P_phosphate | 7.29 | +44.9 | 6 | +0.034 | imidazole, piperazine |
| 2025-mitala-d2o | 283 | 0.18 | 45 | P_phosphate | 7.11 | +56.5 | 7 | +0.039 | cacodylate, imidazole |
| 2025-mitala-d2o | 283 | 0.18 | 46 | P_phosphate | 6.86 | +74.8 | 10 | +0.053 | cacodylate, imidazole, piperazine |
| 2025-mitala-d2o | 283 | 0.33 | 78 | P_phosphate | 6.51 | -40.6 | 5 | -0.034 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | P_phosphate | 6.78 | +45.8 | 6 | +0.031 | TFP, cacodylate, imidazole |
| 2025-mitala-d2o | 298 | 0.33 | 78 | P_phosphate | 6.41 | -43.5 | 6 | -0.035 |  |
| 2025-mitala-d2o | 298 | 0.33 | 79 | P_phosphate | 6.18 | -41.9 | 5 | -0.046 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.18 M
  { label = "P_phosphate", samples = [44, 45, 46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "P_phosphate", samples = [78], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "P_phosphate", samples = [46], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "P_phosphate", samples = [78, 79], reason = "..." },
```

</details>

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 14 | H_piperazine | 7.44 | +6.7 | 6 | -0.141 |  |
| 2025-mitala-d2o | 283 | 0.03 | 15 | H_piperazine | 7.22 | +9.8 | 8 | -0.134 |  |
| 2025-mitala-d2o | 283 | 0.03 | 16 | H_piperazine | 6.97 | +11.2 | 9 | -0.096 |  |
| 2025-mitala-d2o | 283 | 0.03 | 17 | H_piperazine | 6.72 | +10.9 | 9 | -0.063 |  |
| 2025-mitala-d2o | 283 | 0.03 | 18 | H_piperazine | 6.50 | +10.6 | 9 | -0.047 |  |
| 2025-mitala-d2o | 283 | 0.18 | 44 | H_piperazine | 7.29 | -8.6 | 7 | +0.086 | imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 46 | H_piperazine | 6.86 | -10.4 | 9 | +0.054 | cacodylate, imidazole, phosphate |
| 2025-mitala-d2o | 283 | 0.18 | 47 | H_piperazine | 6.64 | -7.5 | 6 | +0.031 |  |
| 2025-mitala-d2o | 283 | 0.18 | 48 | H_piperazine | 6.32 | -11.1 | 9 | +0.040 |  |
| 2025-mitala-d2o | 283 | 0.18 | 49 | H_piperazine | 6.18 | -8.7 | 7 | +0.033 |  |
| 2025-mitala-d2o | 298 | 0.03 | 16 | H_piperazine | 6.87 | +7.2 | 6 | -0.090 |  |
| 2025-mitala-d2o | 298 | 0.03 | 17 | H_piperazine | 6.62 | +7.4 | 6 | -0.059 |  |
| 2025-mitala-d2o | 298 | 0.03 | 18 | H_piperazine | 6.39 | +6.9 | 6 | -0.039 |  |
| 2025-mitala-d2o | 298 | 0.18 | 47 | H_piperazine | 6.54 | -8.1 | 7 | +0.040 | cacodylate, maleate |
| 2025-mitala-d2o | 298 | 0.18 | 48 | H_piperazine | 6.23 | -8.1 | 7 | +0.031 |  |
| 2025-mitala-d2o | 298 | 0.18 | 49 | H_piperazine | 6.08 | -8.5 | 7 | +0.031 |  |
| 2025-mitala-d2o | 310 | 0.18 | 48 | H_piperazine | 6.17 | -8.2 | 7 | +0.035 |  |
| 2025-mitala-d2o | 310 | 0.18 | 49 | H_piperazine | 6.02 | -8.1 | 7 | +0.031 |  |
| 2025-mitala-d2o | 320 | 0.18 | 48 | H_piperazine | 6.14 | -6.5 | 5 | +0.033 |  |
| 2025-mitala-d2o | 320 | 0.18 | 49 | H_piperazine | 5.98 | -7.2 | 6 | +0.031 |  |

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
| 2025-mitala-d2o | 283 | 0.33 | 76 | F_TFP_para | 6.94 | +156.8 | 6 | -0.037 |  |
| 2025-mitala-d2o | 283 | 0.33 | 77 | F_TFP_para | 6.77 | +178.0 | 7 | -0.053 |  |
| 2025-mitala-d2o | 298 | 0.18 | 45 | F_TFP_para | 7.02 | -158.9 | 7 | +0.030 |  |
| 2025-mitala-d2o | 298 | 0.18 | 46 | F_TFP_para | 6.78 | -132.5 | 5 | +0.032 | cacodylate, imidazole, phosphate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.33 M
  { label = "F_TFP_para", samples = [76, 77], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "F_TFP_para", samples = [45, 46], reason = "..." },
```

</details>

### Tris (Tris)

![Tris](plots/Tris.png)
![pKa-Tris](plots/pKa-Tris.png)
![shifts-Tris](plots/shifts-Tris.png)

No possible outliers.

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
