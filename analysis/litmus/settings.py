"""Fixed settings of the calibration. They apply to every dataset, so they live
here and not in the data files."""

# Reference temperature for the temperature dependence of pKa and shifts (K).
T0 = 298.15

# Shift uncertainty of each nucleus (ppm). The absolute values matter, because
# they set how strongly the data weigh against the priors below. 1H and 19F
# follow the scatter seen on the plateaus of the titration curves (about 1 and
# 10 ppb); 31P is set to 5 ppb. Reported parameter uncertainties are still
# rescaled to the scatter actually seen in the residuals (see Fit.scale).
NOISE_PPM = {"1H": 0.001, "19F": 0.010, "31P": 0.005}

# Cap on how much a single peak can weigh. A peak's pH information grows with its
# total shift change, so a 19F peak moving 10 ppm would otherwise dominate the pH
# scale. A peak whose shifts span more than WEIGHT_CAP_PPM has its noise scaled up
# in proportion, so it counts no more than a peak spanning WEIGHT_CAP_PPM.
WEIGHT_CAP_PPM = 1.0

# Priors. Every fitted pKa term and limiting-shift coefficient carries a harmonic
# restraint, ((value - centre) / width)^2 in chi2. Where the data determine a
# term the prior hardly matters; where they do not (a transition seen only at the
# edge of the sampled pH range) the term stays near its centre.
#
# Default widths of the site terms. The centres are rough_pKa for pKa0 and zero
# for the others; a buffer file can set both, per site (see data/README.md).
# The widths span roughly the values seen across well-determined buffers.
SITE_PRIOR_WIDTH = {
    "pKa0": 0.5,     # pH units
    "dH": 60.0,      # kJ/mol
    "dCp": 0.3,      # kJ/mol/K
    "b": 1.0,        # 1/M
}

# Widths of the priors on the temperature and ionic-strength coefficients of the
# limiting shifts (centre zero), per nucleus.
SHIFT_PRIOR_WIDTH = {
    "aT": {"1H": 0.005, "19F": 0.030, "31P": 0.010},   # ppm/K
    "aI": {"1H": 0.2, "19F": 0.3, "31P": 0.5},          # ppm/M
}

# Width of the weak harmonic restraint tying each sample pH to its electrode
# reading (the nominal pH of the peaktrack output, measured at room temperature).
# Indicators fix most samples far more tightly, so for them it has no noticeable
# effect; it holds samples that no indicator determines, typically the most acidic
# or alkaline of a series, near the reading.
PH_ELECTRODE_ERR = 0.5

# A sample whose fitted pH uncertainty exceeds this is reported as undetermined:
# half the electrode restraint, so its pH comes mostly from the meter reading.
UNDETERMINED_PH_ERR = 0.25

# A term whose uncertainty exceeds this fraction of its prior width is reported
# as set by its prior: the data barely determine it.
RESTRAINT_RATIO = 0.5

# Diagnostic only: a block fitted on its own counts as determining a site's pKa,
# for the comparison of block and joint fits in the report, if its uncertainty
# there is below this (pH units).
BLOCK_PKA_ERR = 0.05

# Possible outliers. Absolute shift uncertainties are hard to know, so a point is
# judged against the scatter of its own peak: a shift is listed as a possible
# outlier if its residual exceeds OUTLIER_SCALE times the typical residual of that
# peak in that dataset (1.4826 x median |residual|, but never less than the
# nominal noise of the nucleus above, so that a near-perfect peak does not flag
# tiny residuals). Where the peak is pH-sensitive, its pH discrepancy (below)
# must also exceed OUTLIER_PH: on a steep transition a residual that is large
# against the plateau scatter can still be a negligible disagreement in pH.
OUTLIER_SCALE = 5.0
OUTLIER_PH = 0.03            # pH units

# For information only, each point also gets a pH discrepancy: its residual
# divided by the local slope d(delta)/d(pH), i.e. how far (in pH units) this peak
# disagrees with the sample's fitted pH. It is given only where the peak is
# pH-sensitive: |slope| at least SENSITIVE_FRACTION of that peak's largest slope.
SENSITIVE_FRACTION = 0.1

# How many distinct temperatures / ionic strengths are needed before each term of
# the temperature and ionic-strength model is fitted.
MIN_TEMPERATURES_FOR_DH = 2
MIN_TEMPERATURES_FOR_DCP = 4
MIN_IONIC_STRENGTHS_FOR_B = 2
