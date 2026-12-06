# Calibration: D2O

Anchor: phosphate pKa 2 (source: TODO).

Quality is judged by the **pH discrepancy** of each shift: its residual divided by the local slope d(delta)/d(pH), i.e. how far in pH units the peak disagrees with the sample's fitted pH (only where the peak is pH-sensitive). No absolute shift uncertainty is assumed: parameter uncertainties use the observed scatter of the residuals (1.12 x the nominal values in settings).

## Suggested actions

From each block's own fit. Check each item in the spectra (stack.pdf, peaks/) before excluding anything, and make one change at a time: a single bad peak distorts the whole block, so other problems may disappear once it is dealt with.

### 2026-d2o 298 K 0.03 M

Median pH discrepancy: 0.008.

Each suspect peak was removed in turn and the block refitted. The plot shows the mean pH discrepancy of all the *other* peaks, with the suspect included (grey) and removed (colour): a bad peak drags the others, so removing it makes them agree better.

![checks](plots/checks-2026-d2o-298K-0.03M.png)

Removing **F_TFP_2** brings the other peaks into better agreement (mean pH discrepancy 0.016 → 0.013). Check this peak in the spectra first, then re-run.

If the problem is confined to its transition, exclude only samples 10-17 (within one pH unit of a pKa), keeping the plateaus that pin its limiting shifts. Otherwise exclude the whole peak.

To exclude, add to the `[[block]]` at 298 K, 0.03 M in `data/datasets/2026-d2o/dataset.toml`, giving the reason you found:

```toml
exclude = [
  { label = "F_TFP_2", samples = [10, 11, 12, 13, 14, 15, 16, 17], reason = "..." },
  # or the whole peak: { label = "F_TFP_2", reason = "..." },
]
```

## Warnings

- 2026-d2o 298 K 0.03 M: sample 1 has no informative indicator; its pH is undetermined
- caco pKa 1: not determined by the data. Fitted 1.86 ± 0.43 (standard error), but this comes mainly from the restraint to its rough value 1.85 ± 0.5 in the buffer file. Usually the titration does not reach this pKa.
- gly pKa 1: not determined by the data. Fitted 2.42 ± 0.50 (standard error), but this comes mainly from the restraint to its rough value 2.42 ± 0.5 in the buffer file. Usually the titration does not reach this pKa.
- phosphate pKa 1: not determined by the data. Fitted 2.14 ± 0.10 (standard error), but this comes mainly from the restraint to its rough value 2.15 ± 0.1 in the buffer file. Usually the titration does not reach this pKa.
- phosphate pKa 3: not determined by the data. Fitted 12.30 ± 0.10 (standard error), but this comes mainly from the restraint to its rough value 12.3 ± 0.1 in the buffer file. Usually the titration does not reach this pKa.

## Blocks

| block | anchored | shifts | outliers | median pH discrepancy | largest shift of a sample pH by the joint fit |
|---|---|---|---|---|---|
| 2026-d2o 298 K 0.03 M | yes | 781 | 68 | 0.008 | 0.023 |

*Outliers*: shifts whose pH discrepancy exceeds 0.05 pH units (where the peak is pH-sensitive), or whose residual exceeds 6 times the typical residual of that nucleus (which catches points on plateaus).
*Largest shift of a sample pH by the joint fit*: each block is also fitted on its own; this is the largest difference, over the block's samples, between the pH from that fit and the pH from the fit of all blocks together. A large value means the block disagrees with the others.

## Resonances

| resonance | shifts | typical residual (ppm) | median pH discrepancy | outliers |
|---|---|---|---|---|
| F_DFHBA_1 | 32 | 0.0109 | 0.007 | 0 |
| F_TFP_1 | 32 | 0.0399 | 0.053 | 7 |
| F_TFP_2 | 32 | 0.2557 | 0.256 | 14 |
| H_acetate_1 | 32 | 0.0002 | 0.008 | 0 |
| H_bAla_1 | 32 | 0.0001 | 0.003 | 0 |
| H_bAla_2 | 31 | 0.0003 | 0.016 | 6 |
| H_BTP_1 | 32 | 0.0008 | 0.018 | 5 |
| H_BTP_2 | 32 | 0.0017 | 0.010 | 2 |
| H_BTP_3 | 32 | 0.0005 | 0.008 | 0 |
| H_caco_1 | 32 | 0.0008 | 0.010 | 0 |
| H_chloroacetate_1 | 32 | 0.0002 | 0.007 | 0 |
| H_cyanoacetate_1 | 25 | 0.0037 | 0.004 | 14 |
| H_DFHBA_1 | 31 | 0.0004 | 0.005 | 0 |
| H_formate_1 | 32 | 0.0001 | 0.004 | 0 |
| H_gly_1 | 23 | 0.0005 | 0.006 | 0 |
| H_imid_1 | 31 | 0.0008 | 0.004 | 2 |
| H_imid_2 | 32 | 0.0004 | 0.006 | 0 |
| H_malate_1 | 32 | 0.0004 | 0.007 | 0 |
| H_metimid_1 | 32 | 0.0003 | 0.005 | 0 |
| H_metimid_2 | 32 | 0.0004 | 0.008 | 0 |
| H_piperazine_1 | 32 | 0.0015 | 0.009 | 8 |
| H_succinate_1 | 32 | 0.0001 | 0.004 | 0 |
| H_TFP_1 | 32 | 0.0022 | 0.060 | 10 |
| H_tris_1 | 32 | 0.0001 | 0.003 | 0 |
| P_phosphate_1 | 32 | 0.0034 | 0.008 | 0 |

## pKa parameters

| buffer | site | pKa0 (T0, I = 0) | dH (kJ/mol) | dCp (kJ/mol/K) | b (1/M) | note |
|---|---|---|---|---|---|---|
| acetate | 1 | 4.968 ± 0.0042 |  |  |  |  |
| bAla | 1 | 3.749 ± 0.0078 |  |  |  |  |
| bAla | 2 | 10.09 ± 0.094 |  |  |  |  |
| BTP | 1 | 6.919 ± 0.003 |  |  |  |  |
| BTP | 2 | 9.127 ± 0.015 |  |  |  |  |
| caco | 1 | 1.858 ± 0.43 |  |  |  | restraint-dominated |
| caco | 2 | 6.447 ± 0.0028 |  |  |  |  |
| chloroacetate | 1 | 3.05 ± 0.039 |  |  |  |  |
| cyanoacetate | 1 | 2.711 ± 0.084 |  |  |  |  |
| DFHBA | 1 | 3.07 ± 0.037 |  |  |  |  |
| DFHBA | 2 | 8.578 ± 0.0037 |  |  |  |  |
| formate | 1 | 3.935 ± 0.0076 |  |  |  |  |
| gly | 1 | 2.418 ± 0.5 |  |  |  | restraint-dominated |
| gly | 2 | 9.827 ± 0.052 |  |  |  |  |
| imid | 1 | 7.177 ± 0.0025 |  |  |  |  |
| malate | 1 | 2.314 ± 0.21 |  |  |  |  |
| malate | 2 | 6.335 ± 0.0029 |  |  |  |  |
| metimid | 1 | 8.077 ± 0.0032 |  |  |  |  |
| phosphate | 1 | 2.142 ± 0.1 |  |  |  | restraint-dominated |
| phosphate | 2 | anchor | | | | |
| phosphate | 3 | 12.3 ± 0.1 |  |  |  | restraint-dominated |
| piperazine | 1 | 5.582 ± 0.0029 |  |  |  |  |
| piperazine | 2 | 9.723 ± 0.056 |  |  |  |  |
| succinate | 1 | 4.404 ± 0.013 |  |  |  |  |
| succinate | 2 | 5.812 ± 0.0098 |  |  |  |  |
| TFP | 1 | 7.329 ± 0.003 |  |  |  |  |
| tris | 1 | 8.326 ± 0.0042 |  |  |  |  |

T0 = 298.15 K.

## Plots

Points: observed shifts at the calibration pH. Solid lines: calibration. Dashed lines: each block's own fit. Lower panels: residuals.

![pH-2026-d2o](plots/pH-2026-d2o.png)
![acetate](plots/acetate.png)
![bAla](plots/bAla.png)
![BTP](plots/BTP.png)
![caco](plots/caco.png)
![chloroacetate](plots/chloroacetate.png)
![cyanoacetate](plots/cyanoacetate.png)
![DFHBA](plots/DFHBA.png)
![formate](plots/formate.png)
![gly](plots/gly.png)
![imid](plots/imid.png)
![malate](plots/malate.png)
![metimid](plots/metimid.png)
![phosphate](plots/phosphate.png)
![piperazine](plots/piperazine.png)
![succinate](plots/succinate.png)
![TFP](plots/TFP.png)
![tris](plots/tris.png)
