# Submitting calibration data to NMRLitmus

This guide is for anyone adding a new dataset, and was written for the 2026-27
student projects (one in H₂O, one in D₂O). No knowledge of git is needed: you
will use the GitHub Desktop app and the GitHub website.

**What happens, in one paragraph.** You put your peak-tracking results and a
short description file into a folder, and send it to GitHub as a *pull
request* (a proposed change). GitHub then automatically refits the whole
calibration with your data included, posts a report on the pull request, and
builds a preview of the web app using the new calibration. You read the
report, fix anything it shows up, and send the fixes the same way. When the
report is clean, Chris reviews and accepts ("merges") it.

Contents:

1. [One-off setup](#1-one-off-setup)
2. [Buffers and atom names (agree these first)](#2-buffers-and-atom-names-agree-these-first)
3. [Prepare your data](#3-prepare-your-data)
4. [Describe your dataset: dataset.toml](#4-describe-your-dataset-datasettoml)
5. [Send it to GitHub](#5-send-it-to-github)
6. [Read the report and fix problems](#6-read-the-report-and-fix-problems)
7. [The phosphate anchor table](#7-the-phosphate-anchor-table)
8. [Checklist](#8-checklist)

---

## 1. One-off setup

1. **GitHub account.** Create one at <https://github.com> if you don't have
   one, and send your username to Chris. He will add you as a collaborator on
   `waudbylab/NMRLitmus`. Accept the invitation from the email (or from
   <https://github.com/notifications>). You need this: pull requests from
   personal copies ("forks") don't get a preview.
2. **GitHub Desktop.** Install it from <https://desktop.github.com> and sign in
   with your GitHub account.
3. **A text editor.** Install [VS Code](https://code.visualstudio.com) (free).
   Install its "Even Better TOML" extension: it highlights mistakes in `.toml`
   files as you type. Don't edit `.toml` or `.csv` files in Word or Excel.
4. **Get a copy of the repository.** In GitHub Desktop: *File → Clone
   repository → URL*, enter `https://github.com/waudbylab/NMRLitmus`, choose a
   folder on your computer (not inside OneDrive or Dropbox), and click *Clone*.
5. **Switch to the development branch.** At the top of GitHub Desktop, click
   *Current branch* and choose `calibration-v2`. Everything below starts from
   this branch, not from `main`.
6. **Make your own branch.** Click *Current branch → New branch*. Name it after
   your dataset, e.g. `data/2026-h2o` or `data/2026-d2o`, and make sure it is
   based on `calibration-v2`. Click *Create branch*.

You now have your own working copy. Nothing you do on your branch affects
anyone else until it is merged.

## 2. Buffers and atom names (agree these first)

Every peak in the data has a label saying which buffer and which atom(s) it
comes from, and every label is defined, with a description, in that buffer's
file in `data/buffers/`. These labels go into the published calibration and
into any deposition of the data, so they must name atoms, not just number
peaks.

**This is a change from before.** Most existing buffer files still use numbered
labels such as `H_imid_1` and `F_TFP_2`, and several have no description at
all. Those are not acceptable for deposition. Before either of you submits
data, the labels of every buffer you use must be replaced with atom names, and
every resonance must have a description.

**Agree the names between you.** The buffer files are shared: the H₂O and D₂O
datasets use the same file for each buffer, and so the same labels. So the two
of you should agree every label together, put them in the buffer files, and
send that as one pull request (section 5), before your data pull requests. If
the same atom ends up with different names in H₂O and D₂O, the two datasets
can't be compared.

**Use the buffers that are already there.** Look in `data/buffers/` before
making a new file. If a buffer exists, use its file (and its key, the middle
part of its labels) and rename its labels; don't make a second file for the
same compound. Make a new file (from `data/templates/buffer.toml`) only for a
buffer that isn't there.

**How to name a peak.** A label has three parts separated by underscores:

  `<element>_<buffer key>_<atom name>`

* `<element>` is `H`, `F`, `P`, `C` or `N`, matching the nucleus.
* `<buffer key>` is the buffer's file name: `imid`, `TFP`, `tris`, ...
* `<atom name>` is the name of the atom the peak belongs to, taken from the
  compound's entry in the PDB Chemical Component Dictionary (search for the
  compound at <https://www.rcsb.org>; the atom names are listed on its ligand
  page). These are the names the BMRB uses. For a compound with no entry, use
  IUPAC numbering. Use letters and digits only: no spaces, slashes or hyphens.
* Where several equivalent atoms give one peak (a methyl group, symmetric
  CH₂ groups, ring positions averaged by fast exchange), agree one way of
  naming the group, for example joining the atom names (`H_imid_H4H5`,
  `F_TFP_F2F6`), and use it for every buffer.

For example, imidazole's two peaks would become `H_imid_H2` and
`H_imid_H4H5`, and TFP's `F_TFP_F4`, `F_TFP_F2F6` and `H_TFP_H3H5`, with the
atom names checked against the dictionary entries.

**Describe every peak.** The `description` says, in words, which atoms they
are, e.g. `"H4 and H5 (ring CH), averaged by tautomer exchange"` or
`"CH2 groups adjacent to the sulfonate"`. Someone reading the file must be
able to find the peak in a spectrum without asking you.

**Renaming changes existing data.** The 2025 datasets in `data/datasets/` use
the current labels, so the column headings of their `referencedshifts.csv`
files have to be renamed to match, in the same pull request; otherwise the
check fails. Say in the pull request which labels you renamed, and ask Chris
if you're unsure.

## 3. Prepare your data

### How the data are organised

* A **dataset** is one solvent and one set of sample tubes. Your project is one
  dataset: `2026-h2o` or `2026-d2o`.
* A **block** is one measuring condition: one temperature and one ionic
  strength. A titration series at 0 mM NaCl measured at 283, 298 and 310 K is
  three blocks; the same at 150 and 300 mM NaCl makes nine.
* **Samples are numbered by tube.** Each ionic-strength series is its own set of
  tubes, so number them on: tubes 1-24 in the 0 mM series, 25-48 in the 150 mM
  series, and so on. A tube keeps its number at every temperature.

### Peak tracking

Run peaktrack1d (NMRAnalysis.jl) once per nucleus per block, with the spectra
in tube order. Each run gives an output folder; the calibration reads
`referencedshifts.csv` from it, but keep the whole folder.

1. **Referencing.** ¹H must be referenced to internal DSS at 0 ppm. ¹⁹F and ³¹P
   must be referenced indirectly from the ¹H DSS frequency using Ξ. The
   calibration checks the header lines of `referencedshifts.csv` for this, so
   use the referencing options in peaktrack rather than shifting values
   afterwards.
2. **Peak names.** Name each tracked peak with its label as agreed in section
   2 and written in the buffer file, e.g. `H_imid_H2`. If you named peaks
   differently in peaktrack, rename the column headings in the header row of
   `referencedshifts.csv` (e.g. `H_imid_H2 (ppm)`); change only the names,
   never the numbers. Multiplet lines can be tracked separately as
   `H_imid_H2[1]`, `H_imid_H2[2]`, ...; they are averaged.
3. **Missing peaks** (overlapped, too broad) should be `NA`, not left out or set
   to 0.

### Folders

Put everything in `data/datasets/<your dataset>/` inside your copy of the
repository (in GitHub Desktop: *Repository → Show in Explorer/Finder*). Name the
peaktrack folders `<nucleus>-<temperature>K-<NaCl>mM`:

```
data/datasets/2026-h2o/
  dataset.toml
  1H-283K-0mM/
    referencedshifts.csv
    (the other peaktrack files)
  19F-283K-0mM/
  31P-283K-0mM/
  1H-298K-0mM/
  ...
```

Look at `data/datasets/2025-mitala-h2o/` for a complete example.

## 4. Describe your dataset: dataset.toml

Copy `data/templates/dataset.toml` into your dataset folder and fill it in. Each
line is explained in the template. The important points:

* **One `[[block]]` per temperature and ionic strength**, listing that block's
  peaktrack folders under `shifts`.
* **`temperature_K`** is the *calibrated* sample temperature from your
  methanol-d₄ (or ethylene glycol) thermometer measurements, not the set value.
  Record how you calibrated it in `temperature_calibration`.
* **`ionic_strength_M`** is one value for the whole series (not computed tube by
  tube). Agree the value with Chris, and write the full composition of the
  tubes in `sample_composition` so that it can be recomputed if needed.
* **`samples`** gives the tube number of each spectrum, in order (see above).
* **`electrode_pH`** is your meter reading for each spectrum, exactly as
  displayed. In D₂O this is the uncorrected reading, pH\*; don't add 0.4.
  Electrode readings are used only for comparison plots, never in the fit, so
  just record them carefully, with the meter temperature in `pH_calibration`.

## 5. Send it to GitHub

1. **Commit.** GitHub Desktop lists all your new files on the left. At the
   bottom left, write a short summary such as `Add 2026 H2O dataset` and click
   *Commit to data/2026-h2o*. A commit is a saved snapshot; it is still only on
   your computer.
2. **Publish.** Click *Publish branch* (later: *Push origin*). This uploads it.
3. **Open the pull request.** Click *Create Pull Request* (or *Preview Pull
   Request*). This opens the GitHub website. **Set "base" to `calibration-v2`**
   (it may default to `main`), check that "compare" is your branch, give it a
   title, write a few lines about the dataset, and click *Create pull request*.

From now on, every time you commit and push to your branch, the pull request
updates and the calibration is refitted.

## 6. Read the report and fix problems

After a few minutes the checks at the bottom of the pull request finish.

**If the check fails (red cross),** your data couldn't be read. Click *Details*,
open the step called *Fit the calibration*, and scroll to the bottom: the
message says which file and what's wrong. The usual causes:

| message | what to do |
|---|---|
| `peak X is not defined in data/buffers` | a peak name is misspelled, or the buffer file is missing that label |
| `N spectra, but other nuclei in this block have M` | a nucleus has a missing or extra spectrum |
| `N samples listed for M spectra` / `N electrode readings for M spectra` | the `samples` or `electrode_pH` list has the wrong length |
| `must be referenced to DSS` / `indirectly via Xi` | redo the referencing in peaktrack |
| `Expected ...` with a line number | a typing error in `dataset.toml` (a missing quote, comma or bracket) |

Fix it on your computer, commit, and push again.

**When the check passes (green tick),** a comment appears on the pull request
with links to the preview site and the full report, and a summary. In the
report, look at:

1. **Warnings** near the top.
2. **The pH plot** of your dataset: NMR pH against your meter readings. They
   should agree to within a few tenths, apart from known effects (warm samples
   of amine buffers read at room temperature, for example).
3. **Each buffer:** the curves against pH, the pKa against temperature and
   ionic strength, and the table of **possible outliers**. A possible outlier is
   a shift that fits much worse than the rest of its peak. If several buffers
   are flagged in the same sample, the tube or spectrum is the likely problem
   (wrong temperature, mislabelled spectrum), not the peaks.

**Excluding points.** Go back to the spectra first. If a point really is wrong
(overlap, a picking error, a bad spectrum), copy the suggested line from the
report into the `exclude = [ ... ]` list of that block in `dataset.toml`, and
replace `"..."` with the reason:

```toml
exclude = [
  { label = "F_TFP_2", samples = [9, 10], reason = "overlaps with an impurity at -125.3 ppm" },
  { sample = 31, reason = "spectrum acquired before temperature equilibrated" },
]
```

Rules: never change shift values by hand; re-pick if picking was wrong;
exclude only what you have checked; always give a reason. Excluded points stay
in the data, so the decision can be revisited.

## 7. The phosphate anchor table

NMR shifts alone only give pH *differences* between indicators. The absolute
scale comes from one reference, the second pKa of phosphate, given as a table
in `data/anchors/H2O.toml` and `data/anchors/D2O.toml`. Every pKa in the
calibration moves with it, so it must be right. The current tables are
placeholders. Making the proper one for your solvent is part of your project:
the H₂O student makes `H2O.toml`, the D₂O student makes `D2O.toml`.

### What the table contains

Rows of `[T (K), I (M), pKa]` forming a full grid: every temperature with every
ionic strength. It must cover your conditions and the 2025 ones (283-323 K,
0.03-0.33 M). Between rows the calibration interpolates; outside them it
extrapolates and warns.

The value needed is the **apparent (mixed) pKa** of H₂PO₄⁻ ⇌ H⁺ + HPO₄²⁻ in
NaCl solution:

  pKa′(T, I) = pK₂(T) + log γ(HPO₄²⁻) − log γ(H₂PO₄⁻)

where pK₂(T) is the thermodynamic value (at I = 0) and the γ are the activity
coefficients of the two phosphate ions in the salt solution. The H⁺ term is
absent because pH is defined through the activity of H⁺. It is not simply
"pK₂ minus a Davies correction": phosphate's activity coefficients in NaCl
have been measured directly, and that is what the table should use.

### H₂O

* Bates, R. G. & Acree, S. F. (1943), *J. Res. Natl. Bur. Stand.* **30**, 129:
  the original emf measurements, 0-60 °C, phosphate buffers with and without
  NaCl.
* Partanen, J. I. & Minkkinen, P. O. (2005), *J. Chem. Eng. Data* **50**, 1502,
  and its Part 2: a re-evaluation of those data giving pK₂(T) and equations for
  the activity coefficients of H₂PO₄⁻ and HPO₄²⁻ in NaCl solutions up to about
  0.5 mol kg⁻¹. This is the main source.
* Goldberg, Kishore & Lennen (2002), *J. Phys. Chem. Ref. Data* **31**, 231: a
  check on pK₂ at 25 °C and I = 0 (7.198).

Steps:

1. From Partanen & Minkkinen, write down pK₂(T) and the activity coefficient
   equations, with all their parameters and units.
2. Compute pKa′ at each temperature and ionic strength in the grid.
3. Their equations use molality (mol per kg of water); our ionic strengths are
   in mol/L. Convert, or show that the difference is negligible at these
   concentrations.
4. Check: at 25 °C and I → 0 you should recover 7.198; compare your table with
   the placeholder and explain the differences.

### D₂O

* Paabo, M. & Bates, R. G. (1970), *J. Phys. Chem.* **74**, 706: pK₂ of
  deuteriophosphoric acid in D₂O, 5-50 °C.
* Robinson, Paabo & Bates (1969), *J. Res. Natl. Bur. Stand.* **73A**, 299: the
  isotope effect, ΔpK ≈ 0.56 for this step.

We know of no direct measurements of phosphate activity coefficients in NaCl
solutions in D₂O. Use the same equations as the H₂O student, with the
Debye-Hückel constants recalculated for D₂O (its dielectric constant and
density differ slightly from water's), and state this as an assumption.
Coordinate with the H₂O student so that you use the same equations.

**Use the pD scale.** pD is the thermodynamic acidity in D₂O (the activity of
D⁺), and it is what Paabo & Bates report. pH\*, the uncorrected reading of a
glass electrode calibrated in H₂O buffers, is a property of the electrode, not
of the solution: pD ≈ pH\* + 0.4 at 25 °C, but the correction depends on the
electrode and the temperature. Since this calibration doesn't use electrodes
at all, it should be defined on the solution's own scale. Anyone who wants
pH\* can subtract the correction. So the D₂O table holds pKa′ on the pD scale,
and your meter readings go in `electrode_pH` exactly as displayed (pH\*).

### Submitting the table

Send it the same way as data, on its own branch (e.g. `anchor/h2o`), as its own
pull request:

* `data/anchors/<solvent>.toml` with the new rows, and `source` giving the
  references and a one-line description of the method;
* the calculation, as a spreadsheet or a script, saved alongside it, e.g.
  `data/anchors/H2O-calculation.xlsx`, so anyone can check it.

The report on that pull request shows how every pKa in the calibration moves.

## 8. Checklist

Before asking Chris to review:

- [ ] The pull request is against `calibration-v2`.
- [ ] Every peak label names its atom(s), as agreed between you, and every
      resonance in the buffer files you use has a description.
- [ ] The check passes (green tick).
- [ ] Every block has a calibrated temperature and the agreed ionic strength.
- [ ] `samples` numbers tubes consistently across temperatures, and on across
      ionic-strength series.
- [ ] `electrode_pH` is filled in for every block, as displayed.
- [ ] `sample_composition`, `pH_calibration` and `temperature_calibration` say
      what you did.
- [ ] Every possible outlier in the report has been checked in the spectra,
      and each exclusion has a reason.
- [ ] Your name, email and ORCID are in `[[authors]]`.

If you're stuck, open an issue on GitHub (the *Issues* tab, *New issue*)
describing what you did and pasting the error, or ask Chris.
