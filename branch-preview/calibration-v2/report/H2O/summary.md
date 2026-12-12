# Calibration: H2O

Anchor: phosphate pKa 2 (source: PLACEHOLDER (computed, not a literature table)).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-h2o 283 K 0.03 M | 428 | 2 | 0.008 |
| 2025-mitala-h2o 298 K 0.03 M | 428 | 2 | 0.006 |
| 2025-mitala-h2o 310 K 0.03 M | 427 | 5 | 0.006 |
| 2025-mitala-h2o 283 K 0.18 M | 429 | 4 | 0.006 |
| 2025-mitala-h2o 298 K 0.18 M | 429 | 3 | 0.007 |
| 2025-mitala-h2o 310 K 0.18 M | 425 | 1 | 0.006 |
| 2025-mitala-h2o 283 K 0.33 M | 430 | 0 | 0.004 |
| 2025-mitala-h2o 298 K 0.33 M | 427 | 3 | 0.005 |
| 2025-mitala-h2o 310 K 0.33 M | 423 | 3 | 0.005 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-h2o](plots/pH-2025-mitala-h2o.png)

## Warnings

- caco pKa 1: poorly determined by the data (1.79 ± 0.50, against the rough value 1.85 ± 0.5 in the buffer file).
- maleate pKa 1: poorly determined by the data (1.85 ± 0.50, against the rough value 1.85 ± 0.5 in the buffer file).
- phosphate pKa 1: poorly determined by the data (2.15 ± 0.10, against the rough value 2.15 ± 0.1 in the buffer file).
- phosphate pKa 3: poorly determined by the data (12.30 ± 0.10, against the rough value 12.3 ± 0.1 in the buffer file).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.81 ± 0.0033 | 0.4452 ± 0.28 |  | 0.452 ± 0.016 |  |
| caco | 1 | 1.792 ± 0.5 | -40.38 ± 8.1 |  | -29.26 ± 49 | poorly determined by data |
| caco | 2 | 6.275 ± 0.0019 | -1.723 ± 0.16 |  | 0.4774 ± 0.0086 |  |
| formate | 1 | 3.826 ± 0.011 | -0.2726 ± 0.54 |  | 0.6445 ± 0.061 |  |
| HEPES | 1 | 3.091 ± 0.044 | 4.861 ± 0.69 |  | 1.246 ± 0.055 |  |
| HEPES | 2 | 7.554 ± 0.0018 | 20.67 ± 0.15 |  | 0.8816 ± 0.0081 |  |
| imid | 1 | 6.999 ± 0.0017 | 37.47 ± 0.15 |  | 0.6578 ± 0.0078 |  |
| maleate | 1 | 1.85 ± 0.5 | 994.8 ± 0.13 |  | -346.6 ± 0.38 | poorly determined by data |
| maleate | 2 | 6.305 ± 0.002 | -2.982 ± 0.17 |  | 0.1159 ± 0.0089 |  |
| phosphate | 1 | 2.15 ± 0.1 | 2003 ± 0 |  | -875.8 ± 0.00035 | poorly determined by data |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.3 ± 0.1 | 14.22 ± 7.6 |  | 3.793 ± 1.1 | poorly determined by data |
| piperazine | 1 | 5.4 ± 0.002 | 32.35 ± 0.17 |  | 0.7471 ± 0.0089 |  |
| piperazine | 2 | 9.468 ± 0.038 | 39.91 ± 1.6 |  | 1.095 ± 0.12 |  |
| TFP | 1 | 7.23 ± 0.0021 | 13.68 ± 0.18 |  | 0.4549 ± 0.0093 |  |
| tris | 1 | 8.097 ± 0.0028 | 48.27 ± 0.22 |  | 0.6107 ± 0.012 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 310 | 0.03 | 23 | H_acetate_1 | 5.28 | -2.4 | 6 | +0.033 |  |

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

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 298 | 0.33 | 81 | H_caco_1 | 3.48 | +4.3 | 6 |  | HEPES |
| 2025-mitala-h2o | 310 | 0.33 | 81 | H_caco_1 | 3.46 | +4.2 | 6 |  | HEPES |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.33 M
  { label = "H_caco_1", samples = [81], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_caco_1", samples = [81], reason = "..." },
```

</details>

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
| 2025-mitala-h2o | 283 | 0.18 | 31 | H_HEPES_2 | 9.93 | +8.7 | 8 |  |  |
| 2025-mitala-h2o | 283 | 0.18 | 39 | H_HEPES_3 | 7.41 | -10.7 | 23 | +0.124 |  |
| 2025-mitala-h2o | 283 | 0.18 | 37 | H_HEPES_4 | 8.10 | +11.8 | 13 | -0.428 |  |
| 2025-mitala-h2o | 283 | 0.18 | 38 | H_HEPES_4 | 7.57 | +16.6 | 18 | -0.562 |  |
| 2025-mitala-h2o | 298 | 0.03 | 6 | H_HEPES_3 | 7.58 | -3.4 | 7 | +0.031 |  |
| 2025-mitala-h2o | 298 | 0.18 | 54 | H_HEPES_4 | 3.74 | +4.9 | 5 | -0.061 |  |
| 2025-mitala-h2o | 298 | 0.33 | 80 | H_HEPES_4 | 3.87 | +5.7 | 6 | -0.079 |  |
| 2025-mitala-h2o | 298 | 0.33 | 81 | H_HEPES_4 | 3.48 | -5.4 | 6 | +0.072 | caco |
| 2025-mitala-h2o | 310 | 0.03 | 5 | H_HEPES_4 | 7.75 | +7.2 | 8 | -0.252 |  |
| 2025-mitala-h2o | 310 | 0.03 | 6 | H_HEPES_4 | 7.49 | +7.9 | 8 | -0.234 |  |
| 2025-mitala-h2o | 310 | 0.03 | 22 | H_HEPES_4 | 3.25 | -6.7 | 7 | +0.075 |  |
| 2025-mitala-h2o | 310 | 0.18 | 54 | H_HEPES_4 | 3.73 | +5.9 | 6 | -0.086 |  |
| 2025-mitala-h2o | 310 | 0.33 | 80 | H_HEPES_4 | 3.85 | +6.9 | 7 | -0.113 |  |
| 2025-mitala-h2o | 310 | 0.33 | 81 | H_HEPES_4 | 3.46 | -9.8 | 10 | +0.152 | caco |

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

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 298 | 0.03 | 22 | H_maleate_1 | 3.26 | +3.9 | 6 |  |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_maleate_1", samples = [22], reason = "..." },
```

</details>

### Phosphate (phosphate)

![phosphate](plots/phosphate.png)
![pKa-phosphate](plots/pKa-phosphate.png)
![shifts-phosphate](plots/shifts-phosphate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 310 | 0.03 | 24 | P_phosphate_1 | 8.20 | +21.0 | 5 | +0.068 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.03 M
  { label = "P_phosphate_1", samples = [24], reason = "..." },
```

</details>

### Piperazine (piperazine)

![piperazine](plots/piperazine.png)
![pKa-piperazine](plots/pKa-piperazine.png)
![shifts-piperazine](plots/shifts-piperazine.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.03 | 9 | H_piperazine_1 | 7.01 | +5.6 | 6 | -0.074 |  |
| 2025-mitala-h2o | 283 | 0.03 | 10 | H_piperazine_1 | 6.64 | +5.8 | 6 | -0.040 |  |
| 2025-mitala-h2o | 298 | 0.18 | 32 | H_piperazine_1 | 8.97 | +12.7 | 13 | -0.213 | tris |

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
