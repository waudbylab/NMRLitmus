# Calibration: H2O, 2025-mitala-h2o alone

Anchor: phosphate pKa 2 (source: PLACEHOLDER (computed, not a literature table)).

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
| acetate | 1 | 4.796 ± 0.0027 | 1.598 ± 0.24 |  | 0.4302 ± 0.012 | 0.051 |  |
| cacodylate | 1 | 2.026 ± 0.32 | 10.46 ± 5 |  | 0.5001 ± 0.15 |  | set by prior: pKa0 |
| cacodylate | 2 | 6.275 ± 0.0015 | -1.845 ± 0.13 |  | 0.4945 ± 0.0069 | 0.009 |  |
| formate | 1 | 3.831 ± 0.0098 | 6.175 ± 0.56 |  | 0.4472 ± 0.027 | 0.046 |  |
| HEPES | 1 | 3.182 ± 0.029 | 19.08 ± 0.78 |  | 0.6279 ± 0.028 | 0.094 |  |
| HEPES | 2 | 7.558 ± 0.0014 | 20.81 ± 0.12 |  | 0.8685 ± 0.0064 | 0.014 |  |
| imidazole | 1 | 6.999 ± 0.0014 | 37.38 ± 0.12 |  | 0.6585 ± 0.0062 | 0.004 |  |
| maleate | 1 | 2.099 ± 0.37 | 44.12 ± 10 |  | 0.1738 ± 0.34 |  | set by prior: pKa0 |
| maleate | 2 | 6.308 ± 0.0016 | -2.956 ± 0.14 |  | 0.1083 ± 0.0072 | 0.010 |  |
| phosphate | 1 | 2.151 ± 0.05 | -8.042 ± 3 |  | 0.0001137 ± 0.1 | 0.075 | set by prior: pKa0, dH, b |
| phosphate | 2 | anchor | | | | | |
| phosphate | 3 | 12.3 ± 0.05 | 14.63 ± 2.7 |  | 0.01087 ± 0.095 | 0.138 | set by prior: pKa0, dH, b |
| piperazine | 1 | 5.398 ± 0.0016 | 32.54 ± 0.13 |  | 0.7455 ± 0.0071 | 0.010 |  |
| piperazine | 2 | 9.522 ± 0.027 | 44.83 ± 1.3 |  | 1.116 ± 0.068 | 0.051 |  |
| TFP | 1 | 7.23 ± 0.0017 | 13.68 ± 0.15 |  | 0.4579 ± 0.0077 | 0.010 |  |
| Tris | 1 | 8.1 ± 0.0021 | 48.39 ± 0.17 |  | 0.6024 ± 0.0086 | 0.006 |  |

T0 = 298.15 K. Uncertainties use the observed scatter of the residuals. Block gap: the largest difference (pH units) between the joint fit and a block fitted on its own, over the blocks that determine the site to better than 0.05.

## Buffers

### Acetate (acetate)

![acetate](plots/acetate.png)
![pKa-acetate](plots/pKa-acetate.png)
![shifts-acetate](plots/shifts-acetate.png)

| dataset | T (K) | I (M) | sample | peak | pH | residual (ppb) | × typical | pH discrepancy | other buffers flagged in this sample |
|---|---|---|---|---|---|---|---|---|---|
| 2025-mitala-h2o | 283 | 0.03 | 16 | H_acetate | 4.98 | -7.1 | 7 | +0.079 |  |
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_acetate | 5.24 | +5.1 | 5 | -0.071 | cacodylate, maleate, piperazine |
| 2025-mitala-h2o | 310 | 0.18 | 46 | H_acetate | 5.39 | -12.1 | 12 | +0.193 |  |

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
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_cacodylate | 5.24 | +5.9 | 6 | -0.079 | acetate, maleate, piperazine |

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
| 2025-mitala-h2o | 283 | 0.33 | 81 | H_HEPES_4 | 3.45 | -5.6 | 6 | +0.071 |  |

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
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_maleate | 5.24 | +8.3 | 8 | -0.076 | acetate, cacodylate, piperazine |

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
| 2025-mitala-h2o | 283 | 0.18 | 48 | H_piperazine | 5.24 | -18.9 | 19 | +0.197 | acetate, cacodylate, maleate |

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
