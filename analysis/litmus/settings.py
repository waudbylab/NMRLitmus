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

# A sample whose fitted pH uncertainty exceeds this is reported as undetermined.
UNDETERMINED_PH_ERR = 0.5

# A pKa whose uncertainty exceeds this fraction of its restraint width is reported
# as restraint-dominated: the data barely determine it.
RESTRAINT_RATIO = 0.5

# Quality-control thresholds. Absolute shift uncertainties are hard to know, so
# outliers are judged in two ways that do not depend on them:
#   * pH discrepancy: a shift's residual divided by the local slope d(delta)/d(pH),
#     i.e. how far (in pH units) this peak disagrees with the sample's fitted pH.
#     Used only where the peak is pH-sensitive: |slope| at least
#     SENSITIVE_FRACTION of that peak's largest slope in the block.
#   * residual relative to the typical residual of that nucleus (robust scale),
#     which also catches outliers on plateaus where the slope is small.
SENSITIVE_FRACTION = 0.1
OUTLIER_PH = 0.05            # pH units
OUTLIER_SCALE = 6.0          # multiples of the nucleus's typical residual
BAD_RESONANCE_PH = 0.03      # median pH discrepancy above which a peak is suspect
BAD_RESONANCE_FRACTION = 0.25  # fraction of outlying points above which a peak is suspect
IMPROVEMENT = 0.1            # removing a peak must cut the other peaks' mean pH
                             # discrepancy by this fraction before it is recommended

# How many distinct temperatures / ionic strengths are needed before each term of
# the temperature and ionic-strength model is fitted.
MIN_TEMPERATURES_FOR_DH = 2
MIN_TEMPERATURES_FOR_DCP = 4
MIN_IONIC_STRENGTHS_FOR_B = 2
