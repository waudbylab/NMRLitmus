# Calibration: D2O

Anchor: phosphate pKa 2 (source: TODO).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-d2o 283 K 0.03 M | 390 | 3 | 0.010 |
| 2025-mitala-d2o 298 K 0.03 M | 390 | 2 | 0.008 |
| 2025-mitala-d2o 310 K 0.03 M | 389 | 0 | 0.007 |
| 2025-mitala-d2o 320 K 0.03 M | 390 | 1 | 0.005 |
| 2025-mitala-d2o 283 K 0.18 M | 390 | 0 | 0.007 |
| 2025-mitala-d2o 298 K 0.18 M | 390 | 1 | 0.007 |
| 2025-mitala-d2o 310 K 0.18 M | 389 | 1 | 0.006 |
| 2025-mitala-d2o 320 K 0.18 M | 387 | 2 | 0.007 |
| 2025-mitala-d2o 283 K 0.33 M | 390 | 0 | 0.006 |
| 2025-mitala-d2o 298 K 0.33 M | 388 | 1 | 0.006 |
| 2025-mitala-d2o 310 K 0.33 M | 384 | 4 | 0.005 |
| 2025-mitala-d2o 320 K 0.33 M | 377 | 0 | 0.005 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-d2o](plots/pH-2025-mitala-d2o.png)

## Warnings

- 2025-mitala-d2o 283 K 0.18 M: sample 60 has no informative indicator; its pH is undetermined
- phosphate pKa 1: poorly determined by the data (2.19 ± 0.10, against the rough value 2.15 ± 0.1 in the buffer file).
- phosphate pKa 3: poorly determined by the data (12.33 ± 0.10, against the rough value 12.3 ± 0.1 in the buffer file).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.975 ± 0.0029 | 1.62 ± 0.2 | 0.00634 ± 0.025 | 0.4023 ± 0.012 |  |
| caco | 1 | 2.564 ± 0.049 | 0.5535 ± 3.1 | 0.7581 ± 0.14 | 0.2776 ± 0.17 |  |
| caco | 2 | 6.445 ± 0.0019 | -0.7351 ± 0.13 | -0.08047 ± 0.016 | 0.4266 ± 0.0074 |  |
| DFHBA | 1 | 3.263 ± 0.017 | -3.205 ± 1.1 | 0.1218 ± 0.06 | 0.2077 ± 0.065 |  |
| DFHBA | 2 | 8.582 ± 0.0057 | 18.19 ± 0.39 | -0.1461 ± 0.048 | 0.4876 ± 0.024 |  |
| formate | 1 | 3.95 ± 0.005 | 2.872 ± 0.33 | -0.3396 ± 0.036 | 0.3178 ± 0.02 |  |
| imid | 1 | 7.168 ± 0.0017 | 39.53 ± 0.12 | -0.07184 ± 0.014 | 0.5669 ± 0.0068 |  |
| maleate | 1 | 2.942 ± 0.054 | 0.9018 ± 3.5 | 2.028 ± 0.19 | 0.2982 ± 0.2 |  |
| maleate | 2 | 6.339 ± 0.002 | -1.727 ± 0.14 | -0.1521 ± 0.017 | 0.04522 ± 0.0079 |  |
| phosphate | 1 | 2.191 ± 0.099 | 111.1 ± 29 | -9.674 ± 2.9 | 1.031 ± 1.1 | poorly determined by data |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.33 ± 0.098 | 28.45 ± 3.8 | -0.2996 ± 0.23 | -0.9728 ± 0.34 | poorly determined by data |
| piperazine | 1 | 5.569 ± 0.002 | 34.99 ± 0.13 | 0.002845 ± 0.016 | 0.6809 ± 0.0077 |  |
| piperazine | 2 | 9.897 ± 0.008 | 44.28 ± 0.47 | -0.367 ± 0.036 | 0.9149 ± 0.037 |  |
| TFP | 1 | 7.445 ± 0.002 | 15.29 ± 0.13 | 0.00989 ± 0.017 | 0.3909 ± 0.0079 |  |
| tris | 1 | 8.322 ± 0.0023 | 51.4 ± 0.16 | -0.2483 ± 0.019 | 0.5238 ± 0.0089 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 298 | 0.18 | 52 | H_acetate_1 | 5.21 | -3.1 | 6 | +0.033 |  |
| 2025-mitala-d2o | 298 | 0.33 | 81 | H_acetate_1 | 5.71 | -3.5 | 7 | +0.063 |  |
| 2025-mitala-d2o | 310 | 0.18 | 52 | H_acetate_1 | 5.17 | -4.4 | 9 | +0.044 |  |
| 2025-mitala-d2o | 310 | 0.33 | 83 | H_acetate_1 | 5.07 | +19.8 | 41 | -0.186 | formate, maleate, piperazine |
| 2025-mitala-d2o | 320 | 0.03 | 20 | H_acetate_1 | 5.62 | -2.8 | 6 | +0.048 |  |
| 2025-mitala-d2o | 320 | 0.18 | 51 | H_acetate_1 | 5.42 | +2.9 | 6 | -0.037 |  |
| 2025-mitala-d2o | 320 | 0.18 | 52 | H_acetate_1 | 5.14 | -6.0 | 12 | +0.059 |  |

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
| 2025-mitala-d2o | 310 | 0.33 | 83 | H_formate_1 | 5.07 | +2.5 | 6 | +0.090 | acetate, maleate, piperazine |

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
| 2025-mitala-d2o | 310 | 0.33 | 83 | H_maleate_1 | 5.07 | -8.5 | 10 | +0.105 | acetate, formate, piperazine |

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

No possible outliers.

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-d2o | 283 | 0.03 | 15 | H_piperazine_1 | 7.22 | +7.7 | 7 | -0.102 |  |
| 2025-mitala-d2o | 283 | 0.03 | 16 | H_piperazine_1 | 6.97 | +8.6 | 7 | -0.073 |  |
| 2025-mitala-d2o | 283 | 0.03 | 17 | H_piperazine_1 | 6.71 | +6.9 | 6 | -0.039 |  |
| 2025-mitala-d2o | 298 | 0.03 | 16 | H_piperazine_1 | 6.87 | +6.0 | 5 | -0.074 |  |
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
| 2025-mitala-d2o | 298 | 0.03 | 5 | H_tris_1 | 9.31 | -2.2 | 6 | +0.042 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-d2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_tris_1", samples = [5], reason = "..." },
```

</details>

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
