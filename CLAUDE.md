# CLAUDE.md - guide for AI assistants working on NMRLitmus

NMRLitmus estimates sample pH from NMR chemical shifts of indicator buffers.
One repository holds the raw calibration data, the fitting code, and the web
app, served on GitHub Pages.

## Layout

```
data/                 raw inputs (format: data/README.md)
  buffers/<key>.toml    one file per buffer: resonances, SMILES, charge, rough pKa
  anchors/<solvent>.toml phosphate pK2 table that sets the pH scale
  datasets/<name>/      dataset.toml + peaktrack1d output folders
analysis/             Python fitting (see analysis/README.md)
  litmus/model.py       the physical model: plain functions, one equation each
  litmus/data.py        reading and validating inputs
  litmus/fit.py         global least-squares fit per solvent
  litmus/qc.py          per-block checks (pH discrepancy, removal test)
  litmus/report.py      summary, plots, database.json for the app, HTML report
  run.py                runs everything: python analysis/run.py build
  tools/                synthetic data, JS test vectors, calibration comparison
src/                  React/Vite web app (fits a user's pH with the calibration)
  numerical/bufferModel.js  JS copy of model.py, checked by bufferModel.test.js
public/docs/          static theory / reference / contributing pages
scripts/generate-buffer-docs.js  builds public/docs/buffers.html from database.json
.github/workflows/site.yml       fit, test, build and publish (main + previews)
.github/scripts/publish.sh       writes a build into a folder of gh-pages
julia/                old pipeline, no longer used
```

## Principles

- The science code must be simple enough for a person to read and check.
  Prefer plain functions and explicit loops to clever abstractions.
- All fitting happens in CI from the raw peak positions; there are no
  preliminary or hand-run steps. Data enter only through pull requests.
- `model.py` is the single statement of the model. If it changes, update
  `src/numerical/bufferModel.js` to match and re-run
  `python analysis/tools/test_vectors.py`; `npx vitest run` must pass.
- Absolute shift uncertainties are not known; QC is judged in pH units
  (pH discrepancy) and by what removing a peak does to the others, not by
  chi-squared.
- Write British English. Keep reports short; figures over text.

## Commands

```bash
pip install -r analysis/requirements.txt
python analysis/run.py build            # fit; writes build/
npm ci && npx vitest run                # JS model agrees with Python
mkdir -p public/database public/report
cp build/database.json public/database/ && cp -r build/. public/report/
npm run dev                             # app at http://localhost:5173
```

## Publishing

`site.yml` publishes main to the site root, pull request N to
`pr-preview/pr-N/` and other branches to `branch-preview/<name>/` on the
gh-pages branch, and comments on PRs with the report (images read from the
gh-pages branch via raw.githubusercontent.com). Pages must be set to deploy
from the gh-pages branch. Until main carries site.yml, the sync-main job
builds main with its old Julia pipeline into the gh-pages root.
