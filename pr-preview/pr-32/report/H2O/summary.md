# Calibration: H2O

Anchor: phosphate pKa 2 (source: Partanen & Covington (2005), J. Chem. Eng. Data, Parts 1 and 2; provisional NaCl approximation).

## Blocks

| block | shifts | possible outliers | median pH discrepancy |
|---|---|---|---|
| 2025-mitala-h2o 283 K 0.03 M | 428 | 3 | 0.008 |
| 2025-mitala-h2o 298 K 0.03 M | 427 | 0 | 0.006 |
| 2025-mitala-h2o 310 K 0.03 M | 427 | 0 | 0.006 |
| 2025-mitala-h2o 283 K 0.18 M | 429 | 4 | 0.006 |
| 2025-mitala-h2o 298 K 0.18 M | 430 | 0 | 0.006 |
| 2025-mitala-h2o 310 K 0.18 M | 425 | 1 | 0.005 |
| 2025-mitala-h2o 283 K 0.33 M | 427 | 1 | 0.004 |
| 2025-mitala-h2o 298 K 0.33 M | 424 | 0 | 0.004 |
| 2025-mitala-h2o 310 K 0.33 M | 424 | 0 | 0.005 |

Possible outlier: a residual more than 5 times the typical residual of that peak in its dataset and, where the peak is pH-sensitive, a pH discrepancy above 0.03. pH discrepancy: residual ÷ dδ/dpH, how far in pH units a peak disagrees with its sample's fitted pH. If several buffers are flagged in the same sample, the sample, not the peaks, is the likely problem.

![pH-2025-mitala-h2o](plots/pH-2025-mitala-h2o.png)

## Warnings

- cacodylate pKa 1: set by prior: pKa0 (the data barely determine these terms).
- maleate pKa 1: set by prior: pKa0 (the data barely determine these terms).
- phosphate pKa 1: set by prior: pKa0, dH, b (the data barely determine these terms).
- phosphate pKa 3: set by prior: pKa0, dH, b (the data barely determine these terms).

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | block gap | |
|---|---|---|---|---|---|---|---|
| acetate | 1 | 4.803 ± 0.0028 | 1.642 ± 0.25 |  | 0.04818 ± 0.013 | 0.049 |  |
| cacodylate | 1 | 2.021 ± 0.32 | 11.33 ± 5.1 |  | 0.1742 ± 0.15 |  | set by prior: pKa0 |
| cacodylate | 2 | 6.284 ± 0.0016 | -1.77 ± 0.13 |  | 0.1129 ± 0.0071 | 0.012 |  |
| formate | 1 | 3.834 ± 0.01 | 6.075 ± 0.58 |  | 0.06054 ± 0.029 | 0.045 |  |
| HEPES | 1 | 3.173 ± 0.032 | 19.21 ± 0.8 |  | 0.2534 ± 0.029 | 0.080 |  |
| HEPES | 2 | 7.566 ± 0.0015 | 20.9 ± 0.13 |  | 0.4874 ± 0.0066 | 0.018 |  |
| imidazole | 1 | 7.007 ± 0.0014 | 37.47 ± 0.12 |  | 0.2773 ± 0.0063 | 0.007 |  |
| maleate | 1 | 2.105 ± 0.37 | 45.07 ± 11 |  | -0.06118 ± 0.33 |  | set by prior: pKa0 |
| maleate | 2 | 6.316 ± 0.0016 | -2.886 ± 0.14 |  | -0.2732 ± 0.0074 | 0.013 |  |
| phosphate | 1 | 2.151 ± 0.05 | -8.038 ± 3 |  | -0.0002117 ± 0.1 | 0.075 | set by prior: pKa0, dH, b |
| phosphate | 2 | anchor | | | | | |
| phosphate | 3 | 12.3 ± 0.05 | 14.44 ± 2.6 |  | 0.001498 ± 0.094 | 0.134 | set by prior: pKa0, dH, b |
| piperazine | 1 | 5.407 ± 0.0017 | 32.61 ± 0.14 |  | 0.3638 ± 0.0073 | 0.010 |  |
| piperazine | 2 | 9.53 ± 0.027 | 44.65 ± 1.4 |  | 0.7008 ± 0.066 | 0.051 |  |
| TFP | 1 | 7.238 ± 0.0018 | 13.77 ± 0.15 |  | 0.07664 ± 0.0079 | 0.013 |  |
| Tris | 1 | 8.109 ± 0.0021 | 48.47 ± 0.17 |  | 0.2207 ± 0.0088 | 0.007 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals. Block gap: the largest difference (pH units) between the joint fit and a block fitted on its own, over the blocks that determine the site to better than 0.05.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.03 | 16 | H_acetate | 4.98 | -7.1 | 7 | +0.079 |  |
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_acetate | 5.18 | +5.1 | 5 | -0.071 | cacodylate, maleate, piperazine |
| 2025-mitala-h2o | 310 | 0.18 | 46 | H_acetate | 5.33 | -12.1 | 12 | +0.193 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.03 M
  { label = "H_acetate", samples = [16], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.18 M
  { label = "H_acetate", samples = [48], reason = "..." },
# data/datasets/2025-mitala-h2o/dataset.toml, block 310 K, 0.18 M
  { label = "H_acetate", samples = [46], reason = "..." },
```

</details>

### Cacodylate (cacodylate)

![cacodylate](plots/cacodylate.png)
![pKa-cacodylate](plots/pKa-cacodylate.png)
![shifts-cacodylate](plots/shifts-cacodylate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_cacodylate | 5.18 | +6.0 | 6 | -0.079 | acetate, maleate, piperazine |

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
| 2025-mitala-h2o | 283 | 0.33 | 81 | H_HEPES_4 | 3.36 | -5.6 | 6 | +0.066 |  |

<details><summary>Lines to exclude these points (only after checking the spectra)</summary>

Add the lines you have checked to the `exclude = [ ... ]` list of that block, with the reason.

```toml
# data/datasets/2025-mitala-h2o/dataset.toml, block 283 K, 0.33 M
  { label = "H_HEPES_4", samples = [81], reason = "..." },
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
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_maleate | 5.18 | +8.3 | 8 | -0.076 | acetate, cacodylate, piperazine |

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
| 2025-mitala-h2o | 283 | 0.03 | 9 | H_piperazine | 7.01 | +5.7 | 6 | -0.076 |  |
| 2025-mitala-h2o | 283 | 0.03 | 10 | H_piperazine | 6.64 | +5.9 | 6 | -0.040 |  |
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_piperazine | 5.18 | -18.9 | 19 | +0.197 | acetate, cacodylate, maleate |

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

No possible outliers.

Curves: points are observed shifts at their fitted pH, possible outliers in red; lines are the fit. pKa and limiting-shift plots: points are each block fitted on its own, lines the joint fit.
