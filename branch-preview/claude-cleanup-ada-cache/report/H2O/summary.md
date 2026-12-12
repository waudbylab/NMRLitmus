# Calibration: H2O

Anchor: phosphate pKa 2 (source: PLACEHOLDER (computed, not a literature table)).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-h2o 283 K 0.03 M | 428 | 4 | 0.008 |
| 2025-mitala-h2o 298 K 0.03 M | 427 | 1 | 0.006 |
| 2025-mitala-h2o 310 K 0.03 M | 427 | 0 | 0.007 |
| 2025-mitala-h2o 283 K 0.18 M | 429 | 5 | 0.006 |
| 2025-mitala-h2o 298 K 0.18 M | 430 | 1 | 0.006 |
| 2025-mitala-h2o 310 K 0.18 M | 425 | 1 | 0.005 |
| 2025-mitala-h2o 283 K 0.33 M | 427 | 2 | 0.003 |
| 2025-mitala-h2o 298 K 0.33 M | 424 | 0 | 0.004 |
| 2025-mitala-h2o 310 K 0.33 M | 424 | 1 | 0.005 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-h2o](plots/pH-2025-mitala-h2o.png)

## Warnings

- cacodylate pKa 1: no single block determines it (best ± 0.49), so only pKa0 is fitted, held by the restraint.
- maleate pKa 1: no single block determines it (best ± 0.50), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 1: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.
- phosphate pKa 3: no single block determines it (best ± 0.10), so only pKa0 is fitted, held by the restraint.

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.792 ± 0.0028 | 0.8731 ± 0.25 |  | 0.461 ± 0.013 |  |
| cacodylate | 1 | 1.435 ± 0.49 |  |  |  | no single block determines it (best ± 0.49) |
| cacodylate | 2 | 6.275 ± 0.0016 | -1.582 ± 0.14 |  | 0.4921 ± 0.0072 |  |
| formate | 1 | 3.811 ± 0.0078 | 1.397 ± 0.48 |  | 0.6443 ± 0.034 |  |
| HEPES | 1 | 3.111 ± 0.025 | 5.541 ± 0.61 |  | 1.2 ± 0.041 |  |
| HEPES | 2 | 7.556 ± 0.0015 | 20.97 ± 0.13 |  | 0.8712 ± 0.0068 |  |
| imidazole | 1 | 6.998 ± 0.0015 | 37.53 ± 0.12 |  | 0.6607 ± 0.0065 |  |
| maleate | 1 | 1.672 ± 0.48 |  |  |  | no single block determines it (best ± 0.50) |
| maleate | 2 | 6.306 ± 0.0017 | -2.83 ± 0.14 |  | 0.1157 ± 0.0076 |  |
| phosphate | 1 | 2.127 ± 0.1 |  |  |  | no single block determines it (best ± 0.10) |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.25 ± 0.098 |  |  |  | no single block determines it (best ± 0.10) |
| piperazine | 1 | 5.397 ± 0.0017 | 32.57 ± 0.14 |  | 0.7511 ± 0.0076 |  |
| piperazine | 2 | 9.516 ± 0.028 | 47.23 ± 1.3 |  | 1.038 ± 0.059 |  |
| TFP | 1 | 7.23 ± 0.0017 | 13.82 ± 0.15 |  | 0.4578 ± 0.0079 |  |
| Tris | 1 | 8.099 ± 0.0022 | 48.61 ± 0.18 |  | 0.6032 ± 0.0091 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.03 | 16 | H_acetate | 4.99 | -7.1 | 18 | +0.078 |  |
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_acetate | 5.24 | +5.1 | 13 | -0.071 | cacodylate, maleate, piperazine |
| 2025-mitala-h2o | 310 | 0.18 | 46 | H_acetate | 5.39 | -12.1 | 30 | +0.195 |  |
| 2025-mitala-h2o | 310 | 0.33 | 74 | H_acetate | 5.45 | +2.1 | 5 | -0.033 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_acetate", samples = [16], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_acetate", samples = [48], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_acetate", samples = [46], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.33 M
  { label = "H_acetate", samples = [74], reason = "..." },
```

</details>

### Cacodylate (cacodylate)

![cacodylate](plots/cacodylate.png)
![pKa-cacodylate](plots/pKa-cacodylate.png)
![shifts-cacodylate](plots/shifts-cacodylate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_cacodylate | 5.24 | +6.1 | 10 | -0.080 | acetate, maleate, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_cacodylate", samples = [48], reason = "..." },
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
| 2025-mitala-h2o | 283 | 0.18 | 54 | H_HEPES_4 | 3.74 | +3.2 | 8 | -0.035 |  |
| 2025-mitala-h2o | 283 | 0.33 | 80 | H_HEPES_4 | 3.87 | +3.9 | 10 | -0.047 |  |
| 2025-mitala-h2o | 283 | 0.33 | 81 | H_HEPES_4 | 3.46 | -5.4 | 13 | +0.066 |  |
| 2025-mitala-h2o | 298 | 0.03 | 6 | H_HEPES_3 | 7.58 | -4.4 | 9 | +0.040 |  |
| 2025-mitala-h2o | 298 | 0.18 | 51 | H_HEPES_4 | 4.34 | -4.5 | 11 | +0.119 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_HEPES_4", samples = [54], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_HEPES_4", samples = [80, 81], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.03 M
  { label = "H_HEPES_3", samples = [6], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 298 K, 0.18 M
  { label = "H_HEPES_4", samples = [51], reason = "..." },
```

</details>

### Imidazole (imidazole)

![imidazole](plots/imidazole.png)
![pKa-imidazole](plots/pKa-imidazole.png)
![shifts-imidazole](plots/shifts-imidazole.png)

No possible outliers.

### Maleate (maleate)

![maleate](plots/maleate.png)
![pKa-maleate](plots/pKa-maleate.png)
![shifts-maleate](plots/shifts-maleate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_maleate | 5.24 | +8.3 | 14 | -0.076 | acetate, cacodylate, piperazine |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_maleate", samples = [48], reason = "..." },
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
| 2025-mitala-h2o | 283 | 0.03 | 9 | H_piperazine | 7.01 | +5.8 | 6 | -0.077 |  |
| 2025-mitala-h2o | 283 | 0.03 | 10 | H_piperazine | 6.64 | +5.9 | 6 | -0.041 |  |
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_piperazine | 5.24 | -19.0 | 20 | +0.199 | acetate, cacodylate, maleate |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_piperazine", samples = [9, 10], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_piperazine", samples = [48], reason = "..." },
```

</details>

### 2,4,6-Trifluorophenol (TFP)

![TFP](plots/TFP.png)
![pKa-TFP](plots/pKa-TFP.png)
![shifts-TFP](plots/shifts-TFP.png)

No possible outliers.

### Tris (Tris)

![Tris](plots/Tris.png)
![pKa-Tris](plots/pKa-Tris.png)
![shifts-Tris](plots/shifts-Tris.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.03 | 1 | H_Tris | 9.63 | -2.1 | 5 | +0.049 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_Tris", samples = [1], reason = "..." },
```

</details>

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
