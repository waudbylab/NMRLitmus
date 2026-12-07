"""Fixed settings of the calibration. They apply to every dataset, so they live
here and not in the data files."""

# Reference temperature for the temperature dependence of pKa and shifts (K).
T0 = 298.15

# Relative weights of the nuclei, as a nominal shift uncertainty (ppm). Only the
# ratios matter: reported uncertainties are rescaled to the scatter actually seen
# in the residuals (see Fit.scale), so the absolute values are not assumed.
NOISE_PPM = {"1H": 0.0004, "19F": 0.003, "31P": 0.002}

# Cap on how much a single peak can weigh. A peak's pH information grows with its
# total shift change, so a 19F peak moving 10 ppm would otherwise dominate the pH
# scale. A peak whose shifts span more than WEIGHT_CAP_PPM has its noise scaled up
# in proportion, so it counts no more than a peak spanning WEIGHT_CAP_PPM.
WEIGHT_CAP_PPM = 1.0

# Width of the restraint tying each pKa (at T0, I = 0) to its rough value from the
# buffer file, unless the buffer file gives rough_pKa_err.
ROUGH_PKA_ERR = 0.5

# Width of a very weak tie of each sample pH to its starting value. It exists only
# so that a sample with no informative indicator does not make the fit singular;
# for any sample the indicators cover it has no noticeable effect.
PH_START_ERR = 3.0

# A site gets dH, dCp and b (and its limiting states aT and aI) only if at least
# one block on its own determines its pKa to better than this (pH units). A site
# that no single block pins down, typically one whose pKa lies at or beyond the
# end of the sampled pH range, cannot support terms describing how it changes
# between blocks; fitting them anyway gives nonsense.
MAX_BLOCK_PKA_ERR = 0.05

# A sample whose fitted pH uncertainty exceeds this is reported as undetermined.
UNDETERMINED_PH_ERR = 0.5

# A pKa whose uncertainty exceeds this fraction of its restraint width is reported
# as restraint-dominated: the data barely determine it.
RESTRAINT_RATIO = 0.5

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
