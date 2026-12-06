"""Fixed settings of the calibration. They apply to every dataset, so they live
here and not in the data files."""

# Reference temperature for the temperature dependence of pKa and shifts (K).
T0 = 298.15

# Assumed standard deviation of a measured chemical shift, per nucleus (ppm).
NOISE_PPM = {"1H": 0.0004, "19F": 0.003, "31P": 0.002}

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

# How many distinct temperatures / ionic strengths are needed before each term of
# the temperature and ionic-strength model is fitted.
MIN_TEMPERATURES_FOR_DH = 2
MIN_TEMPERATURES_FOR_DCP = 4
MIN_IONIC_STRENGTHS_FOR_B = 2
