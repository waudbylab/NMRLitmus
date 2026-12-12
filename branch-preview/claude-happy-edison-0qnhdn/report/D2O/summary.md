# Calibration: D2O

Anchor: phosphate pKa 2 (source: TODO).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-d2o 283 K 0.03 M | 390 | 4 | 0.011 |
| 2025-mitala-d2o 298 K 0.03 M | 390 | 2 | 0.009 |
| 2025-mitala-d2o 310 K 0.03 M | 389 | 0 | 0.007 |
| 2025-mitala-d2o 320 K 0.03 M | 390 | 1 | 0.005 |
| 2025-mitala-d2o 283 K 0.18 M | 390 | 0 | 0.007 |
| 2025-mitala-d2o 298 K 0.18 M | 390 | 2 | 0.007 |
| 2025-mitala-d2o 310 K 0.18 M | 389 | 2 | 0.005 |
| 2025-mitala-d2o 320 K 0.18 M | 387 | 2 | 0.007 |
| 2025-mitala-d2o 283 K 0.33 M | 390 | 0 | 0.006 |
| 2025-mitala-d2o 298 K 0.33 M | 388 | 2 | 0.006 |
| 2025-mitala-d2o 310 K 0.33 M | 384 | 4 | 0.006 |
| 2025-mitala-d2o 320 K 0.33 M | 377 | 0 | 0.006 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-d2o](plots/pH-2025-mitala-d2o.png)

## Warnings

- caco pKa 1: no single block determines it (best ± 0.21), so only pKa0 is fitted, held by the restraint.
- maleate pKa 1: no single block determines it (best ± 0.18), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 1: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 3: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.969 ± 0.0029 | 1.852 ± 0.2 | -0.04573 ± 0.024 | 0.4028 ± 0.012 |  |
| caco | 1 | 1.853 ± 0.12 |  |  |  | no single block determines it (best ± 0.21) |
| caco | 2 | 6.448 ± 0.0019 | -0.6489 ± 0.12 | -0.08405 ± 0.016 | 0.4016 ± 0.0072 |  |
| DFHBA | 1 | 3.062 ± 0.016 | -5.316 ± 0.68 | -0.1668 ± 0.044 | 0.437 ± 0.047 |  |
| DFHBA | 2 | 8.585 ± 0.0059 | 18.3 ± 0.4 | -0.1455 ± 0.05 | 0.4633 ± 0.025 |  |
| formate | 1 | 3.911 ± 0.0046 | 3.489 ± 0.29 | -0.4835 ± 0.031 | 0.3486 ± 0.018 |  |
| imid | 1 | 7.17 ± 0.0017 | 39.56 ± 0.11 | -0.07422 ± 0.014 | 0.5533 ± 0.0066 |  |
| maleate | 1 | 2.443 ± 0.062 |  |  |  | no single block determines it (best ± 0.18) |
| maleate | 2 | 6.339 ± 0.002 | -1.819 ± 0.13 | -0.1569 ± 0.017 | 0.02897 ± 0.0076 |  |
| phosphate | 1 | 1.948 ± 0.097 |  |  |  | no single block determines it (best ± 0.10) |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.38 ± 0.067 |  |  |  | no single block determines it (best ± 0.10) |
| piperazine | 1 | 5.568 ± 0.002 | 34.99 ± 0.12 | -0.008383 ± 0.016 | 0.6745 ± 0.0077 |  |
| piperazine | 2 | 9.896 ± 0.0056 | 45.24 ± 0.36 | -0.2707 ± 0.037 | 0.9395 ± 0.021 |  |
| TFP | 1 | 7.446 ± 0.002 | 15.33 ± 0.13 | 0.007315 ± 0.017 | 0.3773 ± 0.0078 |  |
| tris | 1 | 8.324 ± 0.0023 | 51.41 ± 0.15 | -0.2364 ± 0.019 | 0.5105 ± 0.0089 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 298 | 0.18 | 52 | H_acetate_1 | 5.21 | -3.0 | 6 | +0.032 |  |
| 2025-mitala-d2o | 298 | 0.33 | 81 | H_acetate_1 | 5.70 | -3.4 | 7 | +0.061 |  |
| 2025-mitala-d2o | 310 | 0.18 | 52 | H_acetate_1 | 5.17 | -4.2 | 9 | +0.043 |  |
| 2025-mitala-d2o | 310 | 0.33 | 83 | H_acetate_1 | 5.07 | +20.0 | 41 | -0.187 | formate, maleate, piperazine |
| 2025-mitala-d2o | 320 | 0.03 | 20 | H_acetate_1 | 5.62 | -2.9 | 6 | +0.049 |  |
| 2025-mitala-d2o | 320 | 0.18 | 51 | H_acetate_1 | 5.42 | +2.9 | 6 | -0.037 |  |
| 2025-mitala-d2o | 320 | 0.18 | 52 | H_acetate_1 | 5.14 | -6.0 | 13 | +0.059 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_acetate_1", samples = [52], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_acetate_1", samples = [81], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_acetate_1", samples = [52], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_acetate_1", samples = [83], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.03 M
  { label = "H_acetate_1", samples = [20], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 320 K, 0.18 M
  { label = "H_acetate_1", samples = [51, 52], reason = "..." },
```

</details>

### Cacodylate (caco)

![caco](plots/caco.png)
![pKa-caco](plots/pKa-caco.png)
![shifts-caco](plots/shifts-caco.png)

No possible outliers.

### 2,6-Difluoro-4-hydroxybenzoate (DFHBA)

![DFHBA](plots/DFHBA.png)
![pKa-DFHBA](plots/pKa-DFHBA.png)
![shifts-DFHBA](plots/shifts-DFHBA.png)

No possible outliers.

### Formate (formate)

![formate](plots/formate.png)
![pKa-formate](plots/pKa-formate.png)
![shifts-formate](plots/shifts-formate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 310 | 0.33 | 83 | H_formate_1 | 5.07 | +2.2 | 6 | +0.081 | acetate, maleate, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_formate_1", samples = [83], reason = "..." },
```

</details>

### Imidazole (imid)

![imid](plots/imid.png)
![pKa-imid](plots/pKa-imid.png)
![shifts-imid](plots/shifts-imid.png)

No possible outliers.

### Maleate (maleate)

![maleate](plots/maleate.png)
![pKa-maleate](plots/pKa-maleate.png)
![shifts-maleate](plots/shifts-maleate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 310 | 0.33 | 83 | H_maleate_1 | 5.07 | -8.5 | 9 | +0.105 | acetate, formate, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_maleate_1", samples = [83], reason = "..." },
```

</details>

### Phosphate (phosphate)

![phosphate](plots/phosphate.png)
![pKa-phosphate](plots/pKa-phosphate.png)
![shifts-phosphate](plots/shifts-phosphate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 298 | 0.18 | 31 | P_phosphate_1 | 11.12 | +33.3 | 6 | +0.106 |  |
| 2025-mitala-d2o | 298 | 0.33 | 61 | P_phosphate_1 | 11.26 | +32.0 | 6 | +0.083 |  |
| 2025-mitala-d2o | 310 | 0.18 | 31 | P_phosphate_1 | 11.02 | +30.3 | 5 | +0.120 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.18 M
  { label = "P_phosphate_1", samples = [31], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.33 M
  { label = "P_phosphate_1", samples = [61], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.18 M
  { label = "P_phosphate_1", samples = [31], reason = "..." },
```

</details>

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 15 | H_piperazine_1 | 7.22 | +7.6 | 7 | -0.101 |  |
| 2025-mitala-d2o | 283 | 0.03 | 16 | H_piperazine_1 | 6.97 | +8.6 | 7 | -0.073 |  |
| 2025-mitala-d2o | 283 | 0.03 | 17 | H_piperazine_1 | 6.71 | +7.0 | 6 | -0.040 |  |
| 2025-mitala-d2o | 298 | 0.03 | 16 | H_piperazine_1 | 6.87 | +6.0 | 5 | -0.075 |  |
| 2025-mitala-d2o | 310 | 0.33 | 83 | H_piperazine_1 | 5.07 | -11.5 | 10 | +0.104 | acetate, formate, maleate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_piperazine_1", samples = [15, 16, 17], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_piperazine_1", samples = [16], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_piperazine_1", samples = [83], reason = "..." },
```

</details>

### 2,4,6-Trifluorophenol (TFP)

![TFP](plots/TFP.png)
![pKa-TFP](plots/pKa-TFP.png)
![shifts-TFP](plots/shifts-TFP.png)

No possible outliers.

### Tris (tris)

![tris](plots/tris.png)
![pKa-tris](plots/pKa-tris.png)
![shifts-tris](plots/shifts-tris.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 5 | H_tris_1 | 9.69 | -2.2 | 5 | +0.034 |  |
| 2025-mitala-d2o | 298 | 0.03 | 5 | H_tris_1 | 9.31 | -2.1 | 5 | +0.040 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_tris_1", samples = [5], reason = "..." },
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_tris_1", samples = [5], reason = "..." },
```

</details>

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
