# Input data

Everything the calibration uses lives in this folder. All fitting is done by
`analysis/run.py` (run automatically in CI); there are no preliminary steps.

```
data/
  buffers/<key>.toml          one file per buffer
  anchors/<solvent>.toml      the anchor pKa for each solvent (H2O, D2O)
  datasets/<name>/            one folder per dataset
    dataset.toml
    <peaktrack folder>/       one per nucleus per block (peaktrack1d output)
```

## Buffers: `buffers/<key>.toml`

The file name is the buffer key used in peak labels. A label is
`<element>_<key>` for a buffer with one signal of that nucleus (`H_acetate`),
otherwise `<element>_<key>_<short name>` (`F_TFP_ortho`), and every resonance
has a description (see [CONTRIBUTING.md](../CONTRIBUTING.md), section 2). Some
files still use the older numbered labels (`H_BTP_1`) until they are renamed.

| field | meaning |
|---|---|
| `name` | full name |
| `smiles` | structure |
| `protonated_charge` | charge of the fully protonated form |
| `rough_pKa` | approximate pKa values, ascending: starting values and centres of the pKa priors |
| `rough_pKa_err` | optional, one per pKa: widths of the pKa priors (default 0.5) |
| `rough_dH`, `rough_dCp`, `rough_b` | optional, one per pKa: centres of the priors on dH (kJ/mol), dCp (kJ/mol/K) and b (1/M) (default 0) |
| `rough_dH_err`, `rough_dCp_err`, `rough_b_err` | optional, one per pKa: their widths (defaults in `analysis/litmus/settings.py`: 60, 0.3, 1.0) |
| `notes` | optional |
| `[resonances]` | every peak label belonging to this buffer, with its nucleus and a description |

A peak in the data that is not listed under `[resonances]` is an error.

## Anchors: `anchors/<solvent>.toml`

The apparent pKa of the anchor site (phosphate pKa 2) as a table of
`[T (K), I (M), pKa]` rows forming a full grid. Between rows the value is
interpolated linearly in 1/T and in the Davies function D(I); outside the table it
is extrapolated the same way and a warning is reported. Give the source of the
values in `source`.

## Datasets: `datasets/<name>/dataset.toml`

One dataset is one solvent and one set of samples, measured under one or more
conditions (blocks). Sample n is the n-th spectrum in every block, so the same
tube keeps its number at every temperature.

| field | meaning |
|---|---|
| `title`, `authors`, `date_measured` | provenance |
| `solvent` | `"H2O"` (including 10% D2O) or `"D2O"` |
| `referencing` | must be internal DSS for 1H, Xi for other nuclei (checked against the peaktrack headers) |
| `temperature_calibration`, `pH_calibration`, `ionic_strength_control` | free-text notes |
| `[[block]]` | one per condition, see below |

Each block:

| field | meaning |
|---|---|
| `temperature_K` | calibrated sample temperature |
| `ionic_strength_M` | the ionic strength of the series, stated and constant |
| `shifts` | the peaktrack output folders for this block, one per nucleus |
| `samples` | optional: which sample numbers the spectra are, in order (default 1, 2, 3, ...) |
| `electrode_pH` | optional: meter readings, one per spectrum, used only for comparison plots (peaktrack's "Nominal pH" holds planned values, not readings) |
| `exclude` | optional: list of entries, each with a `reason` and any of `label`, `sample` or `samples` (a list). `{ label = "F_TFP_para", samples = [9, 10, 11], reason = ... }` drops those points of one peak; `{ label = ... }` drops a whole peak; `{ sample = ... }` drops a whole sample |

Each peaktrack folder must contain `referencedshifts.csv`. Multiplet lines
(`label[1]`, `label[2]`) are averaged; a centre is missing if any line is. The
"Nominal pH" coordinate is used only as a starting value for the fit; where it
is absent, `electrode_pH` is used instead.

## Adding a dataset

See [CONTRIBUTING.md](../CONTRIBUTING.md) for a step-by-step guide (no git
knowledge needed), and `data/templates/` for templates of `dataset.toml` and of
a buffer file.
