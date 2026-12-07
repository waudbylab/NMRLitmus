"""Least-squares fitting.

fit(blocks, buffers, anchor) fits any set of blocks from one solvent at once.
The parameters are

  * one pH for every sample in every block;
  * for every buffer site: pKa0 (at T0 and I = 0) and, where the blocks that
    contain the buffer span enough temperatures and ionic strengths, dH, dCp
    and b (see settings);
  * for every resonance and ionisation state: delta0 and, likewise, aT and aI.

The anchor site's pKa is not a parameter: in each block it takes the value from
the anchor table at that block's temperature and ionic strength.

The quantity minimised is

  chi2 = sum over shifts ((delta_obs - delta_model) / noise)^2   (noise: see noise())
       + sum over sites  ((pKa0 - rough pKa) / rough pKa err)^2
       + sum over pH     ((pH - starting pH) / PH_START_ERR)^2

A block fit, used for quality control, is this function applied to one block.
The calibration is this function applied to every block of a solvent.
"""
from dataclasses import dataclass

import numpy as np
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix

from . import settings
from .model import apparent_pka, limiting_shift, observed_shift, populations, shift_slope


class Parameters:
    """Named fit parameters, kept in one vector."""

    def __init__(self):
        self.names, self.start, self.index = [], [], {}

    def add(self, name, start):
        self.index[name] = len(self.names)
        self.names.append(name)
        self.start.append(start)

    def __contains__(self, name):
        return name in self.index

    def __len__(self):
        return len(self.names)

    def value(self, x, name, default=0.0):
        return x[self.index[name]] if name in self.index else default


@dataclass
class Observations:
    """All shifts of one resonance used in a fit."""
    label: str
    block: np.ndarray        # index into the list of blocks
    spectrum: np.ndarray     # index of the spectrum within its block
    value: np.ndarray        # ppm
    T: np.ndarray
    I: np.ndarray
    ph_index: np.ndarray     # parameter index of each sample's pH
    noise: float


def noise(nucleus, values):
    """Nominal noise for one peak: the nucleus's value, scaled up if the peak's
    shifts span more than WEIGHT_CAP_PPM (see settings)."""
    span = float(np.ptp(values))
    return settings.NOISE_PPM[nucleus] * max(1.0, span / settings.WEIGHT_CAP_PPM)


def site_terms(nT, nI):
    """Which pKa terms are fitted, given the numbers of distinct T and I."""
    terms = ["pKa0"]
    if nT >= settings.MIN_TEMPERATURES_FOR_DH:
        terms.append("dH")
    if nT >= settings.MIN_TEMPERATURES_FOR_DCP:
        terms.append("dCp")
    if nI >= settings.MIN_IONIC_STRENGTHS_FOR_B:
        terms.append("b")
    return terms


def shift_terms(nT, nI):
    """Which limiting-shift terms are fitted."""
    return ["delta0"] + (["aT"] if nT >= 2 else []) + (["aI"] if nI >= 2 else [])


def fit(blocks, buffers, anchor, start_pH=None, start=None, tolerance=1e-8):
    """Fit blocks (all from one solvent). Returns a Fit. tolerance is passed to
    scipy as ftol, xtol and gtol."""
    start_pH, start = start_pH or {}, start or {}
    T0 = settings.T0

    # -- which buffers and resonances appear, and under which conditions ------
    labels = sorted({label for b in blocks for label in b.shifts})
    keys = sorted({label.split("_")[1] for label in labels})

    def conditions(where):
        Ts = {blocks[i].temperature for i in where}
        Is = {blocks[i].ionic_strength for i in where}
        return len(Ts), len(Is)

    blocks_with = {k: [i for i, b in enumerate(blocks) if any(l.split("_")[1] == k for l in b.shifts)] for k in keys}
    anchor_values = {}   # block index -> (pKa, extrapolated)
    if anchor.buffer in keys:
        for i in blocks_with[anchor.buffer]:
            anchor_values[i] = anchor.pka(blocks[i].temperature, blocks[i].ionic_strength)

    def is_anchor(key, site):
        return key == anchor.buffer and site == anchor.site

    def guess_pH(b, s):
        return start_pH.get((b.name, b.samples[s]), b.nominal_pH[s])

    # -- sites whose rough pKa lies outside the sampled pH range -----------------
    # Such a site never reaches one of its limiting states, so its pKa trades off
    # against that state's shift. Only pKa0 is fitted for it (held by the
    # restraint), and the unreached states get no T or I dependence. The range is
    # taken from the nominal (electrode) pH, which does not depend on any fit; if
    # there is none, every site counts as inside.
    outside = {}      # (key, site) -> (lowest pH, highest pH)
    unreached = {}    # key -> set of states never populated
    for k in keys:
        sampled = [blocks[i].nominal_pH[s] for i in blocks_with[k] for s in range(len(blocks[i].samples))
                   if any(l.split("_")[1] == k and not np.isnan(v) for l, vs in blocks[i].shifts.items()
                          for v in [vs[s]])]
        sampled = [v for v in sampled if np.isfinite(v)]
        unreached[k] = set()
        if not sampled:
            continue
        lo, hi = min(sampled), max(sampled)
        for site in range(1, buffers[k].nsites + 1):
            if is_anchor(k, site):
                continue
            rough = buffers[k].rough_pka[site - 1]
            if rough < lo:
                outside[(k, site)] = (lo, hi)
                unreached[k] |= set(range(0, site))
            elif rough > hi:
                outside[(k, site)] = (lo, hi)
                unreached[k] |= set(range(site, buffers[k].nsites + 1))

    # -- parameters ------------------------------------------------------------
    p = Parameters()
    for i, b in enumerate(blocks):
        for s, sample in enumerate(b.samples):
            if any(not np.isnan(b.shifts[l][s]) and not b.excluded(l, sample) for l in b.shifts):
                guess = guess_pH(b, s)
                p.add(("pH", i, s), guess if np.isfinite(guess) else 7.0)
    for k in keys:
        nT, nI = conditions(blocks_with[k])
        for site in range(1, buffers[k].nsites + 1):
            if is_anchor(k, site):
                continue
            for term in (["pKa0"] if (k, site) in outside else site_terms(nT, nI)):
                name = (term, k, site)
                p.add(name, start.get(name, buffers[k].rough_pka[site - 1] if term == "pKa0" else 0.0))

    # -- observations, grouped by resonance ------------------------------------
    observations = []
    for label in labels:
        rows = [(i, s, b.shifts[label][s]) for i, b in enumerate(blocks) if label in b.shifts
                for s, sample in enumerate(b.samples)
                if not np.isnan(b.shifts[label][s]) and not b.excluded(label, sample)]
        if not rows:
            continue
        bi, si, v = (np.array(c) for c in zip(*rows))
        observations.append(Observations(
            label, bi, si, v.astype(float),
            np.array([blocks[i].temperature for i in bi]),
            np.array([blocks[i].ionic_strength for i in bi]),
            np.array([p.index[("pH", i, s)] for i, s in zip(bi, si)]),
            noise(blocks[bi[0]].nucleus[label], v)))

    # limiting-shift parameters, started from a linear fit at the starting pH
    x0 = np.array(p.start, dtype=float)
    for o in observations:
        k = o.label.split("_")[1]
        nT, nI = len(set(o.T)), len(set(o.I))
        pkas = np.column_stack([_site_pka(p, x0, buffers[k], site, o, anchor_values, is_anchor(k, site), T0)
                                for site in range(1, buffers[k].nsites + 1)])
        guess = _linear_shifts(populations(x0[o.ph_index], pkas), o.value)
        for state in range(buffers[k].nsites + 1):
            for term in (["delta0"] if state in unreached[k] else shift_terms(nT, nI)):
                name = (term, o.label, state)
                p.add(name, start.get(name, guess[state] if term == "delta0" else 0.0))

    restrained = [(p.index[("pKa0", k, site)], buffers[k].rough_pka[site - 1], buffers[k].rough_pka_err[site - 1])
                  for k in keys for site in range(1, buffers[k].nsites + 1) if ("pKa0", k, site) in p]
    ph_params = [j for j, name in enumerate(p.names) if name[0] == "pH"]
    ph_start = np.array([p.start[j] for j in ph_params])

    # -- the model ---------------------------------------------------------------
    def model_inputs(x, o):
        """pH, site pKa values and limiting shifts for every observation in o."""
        k = o.label.split("_")[1]
        buf = buffers[k]
        pkas = np.column_stack([_site_pka(p, x, buf, site, o, anchor_values, is_anchor(k, site), T0)
                                for site in range(1, buf.nsites + 1)])
        deltas = np.column_stack([
            limiting_shift(p.value(x, ("delta0", o.label, j)), p.value(x, ("aT", o.label, j)),
                           p.value(x, ("aI", o.label, j)), o.T, o.I, T0)
            for j in range(buf.nsites + 1)])
        return x[o.ph_index], pkas, deltas

    def predict(x, o):
        return observed_shift(*model_inputs(x, o))

    def slope(x, o):
        return shift_slope(*model_inputs(x, o))

    def residuals(x):
        r = [(o.value - predict(x, o)) / o.noise for o in observations]
        r.append(np.array([(x[j] - rough) / err for j, rough, err in restrained]))
        r.append((x[ph_params] - ph_start) / settings.PH_START_ERR)
        return np.concatenate(r)

    # -- which parameters each residual depends on (speeds up the Jacobian) ---
    nres = sum(len(o.value) for o in observations) + len(restrained) + len(ph_params)
    sparsity = lil_matrix((nres, len(p)), dtype=int)
    row = 0
    for o in observations:
        k = o.label.split("_")[1]
        shared = [j for name, j in p.index.items()
                  if (name[0] in ("pKa0", "dH", "dCp", "b") and name[1] == k) or
                     (name[0] in ("delta0", "aT", "aI") and name[1] == o.label)]
        for n in range(len(o.value)):
            sparsity[row, o.ph_index[n]] = 1
            sparsity[row, shared] = 1
            row += 1
    for j, _, _ in restrained:
        sparsity[row, j] = 1
        row += 1
    for j in ph_params:
        sparsity[row, j] = 1
        row += 1

    result = least_squares(residuals, np.array(p.start, dtype=float), jac_sparsity=sparsity,
                           x_scale="jac", method="trf", ftol=tolerance, xtol=tolerance, gtol=tolerance)
    normalised = [(o.value - predict(result.x, o)) / o.noise for o in observations]
    # Scatter of the residuals relative to the nominal noise: 1.4826 x median |r| is
    # a standard deviation that a few outliers cannot inflate.
    scale = 1.4826 * float(np.median(np.abs(np.concatenate(normalised))))
    # Covariance with the shift noise set to the observed scatter. The restraints
    # and pH ties keep their stated widths.
    J = result.jac.toarray() if hasattr(result.jac, "toarray") else result.jac
    ndata = sum(len(o.value) for o in observations)
    Jd, Jr = J[:ndata], J[ndata:]
    cov = np.linalg.pinv(Jd.T @ Jd / scale**2 + Jr.T @ Jr)
    return Fit(blocks, buffers, anchor, anchor_values, p, result.x, cov, scale, observations,
               normalised, [slope(result.x, o) for o in observations], result, outside)


def _site_pka(p, x, buf, site, o, anchor_values, anchor_site, T0):
    """Apparent pKa of one site for every observation in o."""
    if anchor_site:
        return np.array([anchor_values[i][0] for i in o.block])
    v = lambda term: p.value(x, (term, buf.key, site))
    return apparent_pka(v("pKa0"), v("dH"), v("dCp"), v("b"), buf.site_charge(site), o.T, o.I, T0)


def _linear_shifts(pops, values):
    """Limiting shifts that best reproduce values given populations: a starting
    guess only. A small pull towards the mean keeps unpopulated states sensible."""
    n = pops.shape[1]
    lam = 1e-2
    A = np.vstack([pops, lam * np.eye(n)])
    y = np.concatenate([values, np.full(n, lam * values.mean())])
    return np.linalg.lstsq(A, y, rcond=None)[0]


@dataclass
class Fit:
    blocks: list
    buffers: dict
    anchor: object
    anchor_values: dict
    parameters: Parameters
    x: np.ndarray
    cov: np.ndarray          # with the shift noise set to the observed scatter
    scale: float             # observed scatter relative to the nominal noise
    observations: list
    normalised_residuals: list
    slopes: list             # d(delta)/d(pH) at each observation, ppm per pH unit
    result: object
    outside: dict            # (key, site) -> sampled pH range, for sites whose rough pKa lies outside it

    def term(self, name):
        """(value, uncertainty) of a parameter, or None if it was not fitted.

        The shift noise behind it is the scatter actually seen in the residuals,
        so it does not depend on the absolute noise levels in settings.
        """
        if name not in self.parameters:
            return None
        j = self.parameters.index[name]
        return self.x[j], np.sqrt(max(self.cov[j, j], 0.0))

    def pH(self, block, spectrum):
        return self.term(("pH", block, spectrum))

    def site_pka(self, key, site, T, I):
        """Apparent pKa of a site at (T, I) from the fitted parameters."""
        buf = self.buffers[key]
        if key == self.anchor.buffer and site == self.anchor.site:
            return self.anchor.pka(T, I)[0]
        v = lambda term: self.parameters.value(self.x, (term, key, site))
        return float(apparent_pka(v("pKa0"), v("dH"), v("dCp"), v("b"), buf.site_charge(site), T, I, settings.T0))

    def curve(self, label, pH, T, I, slope=False):
        """Predicted shift of a resonance (or its slope) over an array of pH at (T, I)."""
        key = label.split("_")[1]
        buf = self.buffers[key]
        pH = np.asarray(pH, dtype=float)
        pkas = np.array([[self.site_pka(key, site, T, I) for site in range(1, buf.nsites + 1)]] * len(pH))
        deltas = np.array([[limiting_shift(self.parameters.value(self.x, ("delta0", label, j)),
                                           self.parameters.value(self.x, ("aT", label, j)),
                                           self.parameters.value(self.x, ("aI", label, j)), T, I, settings.T0)
                            for j in range(buf.nsites + 1)]] * len(pH))
        return (shift_slope if slope else observed_shift)(pH, pkas, deltas)

    def points(self):
        """One record per shift used in the fit.

        residual   observed - fitted shift (ppm)
        typical    typical residual of this peak in this dataset (robust, ppm)
        outlier    |residual| > OUTLIER_SCALE x typical, and, where the peak is
                   pH-sensitive, |dpH| > OUTLIER_PH
        dpH        residual / slope: how far, in pH units, this peak disagrees with
                   the sample's fitted pH (nan where the peak is not pH-sensitive)
        """
        residuals = [r * o.noise for o, r in zip(self.observations, self.normalised_residuals)]

        # typical residual of each peak in each dataset
        collected = {}
        for o, res in zip(self.observations, residuals):
            for i in sorted(set(o.block)):
                key = (self.blocks[i].dataset, o.label)
                collected.setdefault(key, []).append(res[o.block == i])
        typical = {}
        for (dataset, label), rs in collected.items():
            nucleus = next(b.nucleus[label] for b in self.blocks if label in b.nucleus)
            robust = 1.4826 * float(np.median(np.abs(np.concatenate(rs))))
            typical[(dataset, label)] = max(robust, settings.NOISE_PPM[nucleus])

        records = []
        for o, res, g in zip(self.observations, residuals, self.slopes):
            for i in sorted(set(o.block)):
                keep = o.block == i
                b = self.blocks[i]
                nucleus = b.nucleus[o.label]
                t = typical[(b.dataset, o.label)]
                pH = self.x[o.ph_index[keep]]
                grid = np.linspace(pH.min(), pH.max(), 200)
                steepest = np.max(np.abs(self.curve(o.label, grid, b.temperature, b.ionic_strength, slope=True)))
                for s, r, gi, ph in zip(o.spectrum[keep], res[keep], g[keep], pH):
                    sensitive = abs(gi) >= settings.SENSITIVE_FRACTION * steepest
                    dpH = r / gi if sensitive else float("nan")
                    outlier = abs(r) > settings.OUTLIER_SCALE * t and (not sensitive or abs(dpH) > settings.OUTLIER_PH)
                    records.append(dict(block=i, dataset=b.dataset, sample=b.samples[s], label=o.label,
                                        nucleus=nucleus, pH=float(ph), residual=float(r), dpH=float(dpH),
                                        typical=t, outlier=bool(outlier)))
        return records

    def restraint_dominated(self):
        """Sites whose pKa0 the data barely determine."""
        out = []
        for name in self.parameters.names:
            if name[0] == "pKa0":
                _, k, site = name
                err = self.term(name)[1]
                if err > settings.RESTRAINT_RATIO * self.buffers[k].rough_pka_err[site - 1]:
                    out.append((k, site, err))
        return out

    def site_note(self, key, site):
        """Short note for tables and plots on how well the data determine a site."""
        if (key, site) in self.outside:
            lo, hi = self.outside[(key, site)]
            return f"outside the sampled pH range, {lo:.1f} to {hi:.1f}"
        if any((k, s) == (key, site) for k, s, _ in self.restraint_dominated()):
            return "poorly determined by data"
        return ""

    def undetermined_samples(self):
        out = []
        for name in self.parameters.names:
            if name[0] == "pH":
                _, i, s = name
                if self.term(name)[1] > settings.UNDETERMINED_PH_ERR:
                    out.append((i, s))
        return out
