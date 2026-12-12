# Calibration: H2O

Anchor: phosphate pKa 2 (source: PLACEHOLDER (computed, not a literature table)).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-h2o 283 K 0.03 M | 428 | 2 | 0.008 |
| 2025-mitala-h2o 298 K 0.03 M | 428 | 1 | 0.006 |
| 2025-mitala-h2o 310 K 0.03 M | 427 | 4 | 0.006 |
| 2025-mitala-h2o 283 K 0.18 M | 429 | 4 | 0.006 |
| 2025-mitala-h2o 298 K 0.18 M | 429 | 3 | 0.007 |
| 2025-mitala-h2o 310 K 0.18 M | 425 | 1 | 0.006 |
| 2025-mitala-h2o 283 K 0.33 M | 430 | 0 | 0.004 |
| 2025-mitala-h2o 298 K 0.33 M | 427 | 2 | 0.005 |
| 2025-mitala-h2o 310 K 0.33 M | 423 | 2 | 0.005 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-h2o](plots/pH-2025-mitala-h2o.png)

## Warnings

- caco pKa 1: no single block determines it (best ± 0.50), so only pKa0 is fitted, held by the restraint.
- maleate pKa 1: no single block determines it (best ± 0.50), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 1: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 3: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.806 ± 0.0031 | 0.3983 ± 0.27 |  | 0.4361 ± 0.015 |  |
| caco | 1 | 1.485 ± 0.49 |  |  |  | no single block determines it (best ± 0.50) |
| caco | 2 | 6.274 ± 0.0019 | -1.658 ± 0.15 |  | 0.4917 ± 0.0082 |  |
| formate | 1 | 3.824 ± 0.008 | -0.226 ± 0.51 |  | 0.6466 ± 0.035 |  |
| HEPES | 1 | 3.1 ± 0.026 | 4.876 ± 0.63 |  | 1.244 ± 0.042 |  |
| HEPES | 2 | 7.553 ± 0.0017 | 20.75 ± 0.14 |  | 0.8833 ± 0.0076 |  |
| imid | 1 | 6.998 ± 0.0017 | 37.54 ± 0.14 |  | 0.6597 ± 0.0074 |  |
| maleate | 1 | 2.106 ± 0.42 |  |  |  | no single block determines it (best ± 0.50) |
| maleate | 2 | 6.306 ± 0.0019 | -2.953 ± 0.16 |  | 0.112 ± 0.0086 |  |
| phosphate | 1 | 2.129 ± 0.1 |  |  |  | no single block determines it (best ± 0.10) |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.22 ± 0.098 |  |  |  | no single block determines it (best ± 0.10) |
| piperazine | 1 | 5.397 ± 0.002 | 32.5 ± 0.16 |  | 0.7488 ± 0.0086 |  |
| piperazine | 2 | 9.465 ± 0.026 | 43.37 ± 1.2 |  | 1.12 ± 0.065 |  |
| TFP | 1 | 7.229 ± 0.002 | 13.76 ± 0.17 |  | 0.4568 ± 0.0089 |  |
| tris | 1 | 8.096 ± 0.0024 | 48.46 ± 0.2 |  | 0.6132 ± 0.01 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 310 | 0.03 | 23 | H_acetate_1 | 5.27 | -2.4 | 6 | +0.032 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_acetate_1", samples = [23], reason = "..." },
```

</details>

### Cacodylate (caco)

![caco](plots/caco.png)
![pKa-caco](plots/pKa-caco.png)
![shifts-caco](plots/shifts-caco.png)

No possible outliers.

### Formate (formate)

![formate](plots/formate.png)
![pKa-formate](plots/pKa-formate.png)
![shifts-formate](plots/shifts-formate.png)

No possible outliers.

### HEPES (HEPES)

![HEPES](plots/HEPES.png)
![pKa-HEPES](plots/pKa-HEPES.png)
![shifts-HEPES](plots/shifts-HEPES.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.18 | 31 | H_HEPES_2 | 9.91 | +8.7 | 8 |  |  |
| 2025-mitala-h2o | 283 | 0.18 | 39 | H_HEPES_3 | 7.40 | -10.7 | 23 | +0.124 |  |
| 2025-mitala-h2o | 283 | 0.18 | 37 | H_HEPES_4 | 8.10 | +11.8 | 13 | -0.428 |  |
| 2025-mitala-h2o | 283 | 0.18 | 38 | H_HEPES_4 | 7.57 | +16.6 | 18 | -0.562 |  |
| 2025-mitala-h2o | 298 | 0.03 | 6 | H_HEPES_3 | 7.58 | -3.4 | 7 | +0.031 |  |
| 2025-mitala-h2o | 298 | 0.18 | 54 | H_HEPES_4 | 3.72 | +4.9 | 5 | -0.063 |  |
| 2025-mitala-h2o | 298 | 0.33 | 80 | H_HEPES_4 | 3.84 | +5.7 | 6 | -0.081 |  |
| 2025-mitala-h2o | 298 | 0.33 | 81 | H_HEPES_4 | 3.42 | -5.4 | 6 | +0.079 |  |
| 2025-mitala-h2o | 310 | 0.03 | 5 | H_HEPES_4 | 7.75 | +7.2 | 8 | -0.253 |  |
| 2025-mitala-h2o | 310 | 0.03 | 6 | H_HEPES_4 | 7.49 | +7.9 | 8 | -0.234 |  |
| 2025-mitala-h2o | 310 | 0.03 | 22 | H_HEPES_4 | 3.23 | -6.8 | 7 | +0.078 |  |
| 2025-mitala-h2o | 310 | 0.18 | 54 | H_HEPES_4 | 3.71 | +5.9 | 6 | -0.088 |  |
| 2025-mitala-h2o | 310 | 0.33 | 80 | H_HEPES_4 | 3.82 | +6.9 | 7 | -0.117 |  |
| 2025-mitala-h2o | 310 | 0.33 | 81 | H_HEPES_4 | 3.41 | -9.7 | 10 | +0.165 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_HEPES_2", samples = [31], reason = "..." },
  { label = "H_HEPES_3", samples = [39], reason = "..." },
  { label = "H_HEPES_4", samples = [37, 38], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_HEPES_3", samples = [6], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_HEPES_4", samples = [54], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_HEPES_4", samples = [80, 81], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "H_HEPES_4", samples = [5, 6, 22], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_HEPES_4", samples = [54], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_HEPES_4", samples = [80, 81], reason = "..." },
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

No possible outliers.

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
| 2025-mitala-h2o | 283 | 0.03 | 9 | H_piperazine_1 | 7.01 | +5.6 | 6 | -0.074 |  |
| 2025-mitala-h2o | 283 | 0.03 | 10 | H_piperazine_1 | 6.64 | +5.8 | 6 | -0.040 |  |
| 2025-mitala-h2o | 298 | 0.18 | 32 | H_piperazine_1 | 8.97 | +12.8 | 13 | -0.212 | tris |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_piperazine_1", samples = [9, 10], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_piperazine_1", samples = [32], reason = "..." },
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
| 2025-mitala-h2o | 298 | 0.18 | 32 | H_tris_1 | 8.97 | -5.7 | 14 | +0.074 | piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_tris_1", samples = [32], reason = "..." },
```

</details>

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
