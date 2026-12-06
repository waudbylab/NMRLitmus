/**
 * Buffer Model Module
 *
 * Handles pKa corrections for temperature and ionic strength,
 * ionisation state populations, and chemical shift predictions.
 */

// ---------------------------------------------------------------------------
// pKa at temperature T and ionic strength I.
//
// These functions mirror analysis/litmus/model.py and data.py (Anchor.pka)
// line for line, so that the app uses exactly the model that was fitted.
// Test vectors generated from the Python code check this (bufferModel.test.js).
//
// pH is the operational (electrode) scale, so pKa values are mixed constants.
// Energies in kJ/mol, temperatures in K, ionic strength in mol/L.
// ---------------------------------------------------------------------------

const R = 8.314462618e-3; // gas constant, kJ mol-1 K-1
const LN10 = Math.log(10);

/**
 * Extract value from a value that may include uncertainty.
 * Values can be either a number or [value, uncertainty] array.
 *
 * @param {number|Array<number>} valueWithUncertainty - Value or [value, uncertainty]
 * @returns {number} The value
 */
export function getValue(valueWithUncertainty) {
  if (Array.isArray(valueWithUncertainty)) {
    return valueWithUncertainty[0];
  }
  return valueWithUncertainty;
}

/**
 * Extract uncertainty from a value that may include uncertainty.
 *
 * @param {number|Array<number>} valueWithUncertainty - Value or [value, uncertainty]
 * @returns {number} The uncertainty (0 if not provided)
 */
export function getUncertainty(valueWithUncertainty) {
  if (Array.isArray(valueWithUncertainty)) {
    return valueWithUncertainty[1] ?? 0;
  }
  return 0;
}

/** Debye-Huckel constant A for water as a function of temperature (K). */
export function debyeHuckelA(T) {
  const t = T - 273.15;
  return 0.4918 + 6.6098e-4 * t + 5.0231e-6 * t * t;
}

/** Davies function D(I) = sqrt(I)/(1 + sqrt(I)) - 0.3 I. */
export function davies(I) {
  const s = Math.sqrt(I);
  return s / (1 + s) - 0.3 * I;
}

/** Change in squared charge for HA(z) -> A(z-1); H+ is absent because pH is an activity. */
export function chargeTerm(z) {
  return (z - 1) ** 2 - z ** 2;
}

/** Coefficient of dH in pKa(T): (1/T - 1/T0) / (R ln 10). */
export function enthalpyTerm(T, T0) {
  return (1 / T - 1 / T0) / (R * LN10);
}

/** Coefficient of dCp in pKa(T): (1 - T0/T - ln(T/T0)) / (R ln 10). */
export function heatCapacityTerm(T, T0) {
  return (1 - T0 / T - Math.log(T / T0)) / (R * LN10);
}

/**
 * Apparent pKa of a fitted site:
 * pKa' = pKa0 + dH h(T) + dCp c(T) - A(T) chargeTerm(z) D(I) + b I.
 *
 * @param {Object} p - pKa parameters: pKa, dH_kJ_mol, dCp_kJ_mol_K, b_per_M, protonated_charge
 * @param {number} T - Temperature (K)
 * @param {number} I - Ionic strength (M)
 * @param {number} T0 - Reference temperature (K) at which pKa (= pKa0, at I = 0) is given
 */
export function apparentPKa(p, T, I, T0 = 298.15) {
  return getValue(p.pKa)
    + getValue(p.dH_kJ_mol ?? 0) * enthalpyTerm(T, T0)
    + getValue(p.dCp_kJ_mol_K ?? 0) * heatCapacityTerm(T, T0)
    - debyeHuckelA(T) * chargeTerm(p.protonated_charge ?? 0) * davies(I)
    + getValue(p.b_per_M ?? 0) * I;
}

/**
 * Interval index i of an ascending grid used for x, and the fraction u of the
 * way from grid[i] to grid[i + 1]. Outside the grid the end interval is used,
 * so u falls outside [0, 1] and the result is a linear extrapolation.
 */
function cell(grid, x) {
  if (grid.length === 1) return [0, 0];
  let i = 0;
  while (i < grid.length - 2 && x > grid[i + 1]) i++;
  return [i, (x - grid[i]) / (grid[i + 1] - grid[i])];
}

/**
 * Anchor pKa at (T, I) from its table, linear in 1/T and in D(I).
 *
 * @param {Object} anchor - { temperature_K: [...], ionic_strength_M: [...], pKa: [[...]] }
 *   with pKa[a][c] at temperature_K[a] and ionic_strength_M[c], both ascending
 * @returns {{pKa: number, extrapolated: boolean}}
 */
export function anchorPKa(anchor, T, I) {
  const temps = anchor.temperature_K;
  const strengths = anchor.ionic_strength_M;
  // 1/T falls as T rises, so reverse the temperature axis to keep it ascending
  const xs = temps.map(t => 1 / t).reverse();
  const p = [...anchor.pKa].reverse();
  const ys = strengths.map(davies);
  const [i, u] = cell(xs, 1 / T);
  const [j, v] = cell(ys, davies(I));
  let value;
  if (xs.length === 1 && ys.length === 1) {
    value = p[0][0];
  } else if (xs.length === 1) {
    value = (1 - v) * p[0][j] + v * p[0][j + 1];
  } else if (ys.length === 1) {
    value = (1 - u) * p[i][0] + u * p[i + 1][0];
  } else {
    value = (1 - u) * (1 - v) * p[i][j] + u * (1 - v) * p[i + 1][j]
      + (1 - u) * v * p[i][j + 1] + u * v * p[i + 1][j + 1];
  }
  const extrapolated = !(Math.min(...temps) <= T && T <= Math.max(...temps)
    && Math.min(...strengths) <= I && I <= Math.max(...strengths));
  return { pKa: value, extrapolated };
}

/**
 * Calculate pKa at given temperature and ionic strength: from the anchor table
 * for the anchor site, otherwise from the fitted parameters.
 *
 * @param {Object} pKaParams - pKa parameters object from database
 * @param {number} temperature - Temperature (K)
 * @param {number} ionicStrength - Ionic strength (M)
 * @param {number} referenceTemperature - Reference temperature (K)
 * @returns {number} Apparent pKa
 */
export function calculatePKa(pKaParams, temperature, ionicStrength, referenceTemperature = 298.15) {
  if (pKaParams.anchor) {
    return anchorPKa(pKaParams.anchor, temperature, ionicStrength).pKa;
  }
  return apparentPKa(pKaParams, temperature, ionicStrength, referenceTemperature);
}

/**
 * Calculate ionisation state fractions at a given pH.
 *
 * For a molecule with N ionisation states (0 to N-1) and N-1 pKa values:
 * The fraction in each state is determined by the Henderson-Hasselbalch relationships.
 *
 * @param {number} pH - The pH value
 * @param {Array<number>} pKaValues - Array of pKa values (sorted, ascending)
 * @returns {Array<number>} Array of fractions for each ionisation state (0 = most protonated)
 */
export function ionisationFractions(pH, pKaValues) {
  const n = pKaValues.length + 1; // Number of ionisation states

  if (n === 1) {
    return [1.0]; // No ionisation
  }

  // Calculate relative populations using cumulative products
  // For state idx: relative population = product of 10^(pKa_k - pH) for k > idx
  const relatives = new Array(n).fill(1);

  for (let stateIdx = 0; stateIdx < n; stateIdx++) {
    for (let pKaIdx = stateIdx; pKaIdx < pKaValues.length; pKaIdx++) {
      relatives[stateIdx] *= Math.pow(10, pKaValues[pKaIdx] - pH);
    }
  }

  // Normalize to get fractions
  const total = relatives.reduce((sum, r) => sum + r, 0);
  return relatives.map(r => r / total);
}

/**
 * Calculate the limiting chemical shift for a resonance at given conditions.
 * Applies temperature and ionic strength corrections to the base shift.
 *
 * @param {Object} limitingShift - Limiting shift object from database
 * @param {number} temperature - Temperature (K)
 * @param {number} ionicStrength - Ionic strength (M)
 * @param {number} referenceTemperature - Reference temperature (K)
 * @param {number} referenceIonicStrength - Reference ionic strength (M)
 * @returns {number} Corrected chemical shift (ppm)
 */
export function calculateLimitingShift(
  limitingShift,
  temperature,
  ionicStrength,
  referenceTemperature = 298.15,
  referenceIonicStrength = 0
) {
  let shift = getValue(limitingShift.shift_ppm);

  // Temperature correction
  const tempCoeff = getValue(limitingShift.temperature_coefficient_ppm_per_K ?? 0);
  shift += tempCoeff * (temperature - referenceTemperature);

  // Ionic strength correction
  const ionicCoeff = getValue(limitingShift.ionic_strength_coefficient_ppm_per_M ?? 0);
  shift += ionicCoeff * (ionicStrength - referenceIonicStrength);

  return shift;
}

/**
 * Predict the observed chemical shift for a resonance at given conditions.
 * The observed shift is a population-weighted average of limiting shifts.
 *
 * δ_obs = Σ(f_i × δ_i)
 *
 * @param {Object} resonance - Resonance object from database
 * @param {Array<number>} pKaValues - Corrected pKa values at current conditions
 * @param {number} pH - The pH value
 * @param {number} temperature - Temperature (K)
 * @param {number} ionicStrength - Ionic strength (M)
 * @param {number} referenceTemperature - Reference temperature (K)
 * @param {number} referenceIonicStrength - Reference ionic strength (M)
 * @returns {number} Predicted chemical shift (ppm)
 */
export function predictShift(
  resonance,
  pKaValues,
  pH,
  temperature,
  ionicStrength,
  referenceTemperature = 298.15,
  referenceIonicStrength = 0
) {
  // Get ionisation fractions
  const fractions = ionisationFractions(pH, pKaValues);

  // Calculate weighted average shift
  let observedShift = 0;

  for (const limitingShift of resonance.limiting_shifts) {
    const stateIndex = limitingShift.ionisation_state;
    const fraction = fractions[stateIndex] ?? 0;

    const shift = calculateLimitingShift(
      limitingShift,
      temperature,
      ionicStrength,
      referenceTemperature,
      referenceIonicStrength
    );

    observedShift += fraction * shift;
  }

  return observedShift;
}

/**
 * Get all corrected pKa values for a buffer at given conditions.
 *
 * @param {Object} buffer - Buffer object from database
 * @param {number} temperature - Temperature (K)
 * @param {number} ionicStrength - Ionic strength (M)
 * @param {number} referenceTemperature - Reference temperature (K)
 * @returns {Array<number>} Array of corrected pKa values (sorted)
 */
export function getBufferPKaValues(buffer, temperature, ionicStrength, referenceTemperature = 298.15) {
  return buffer.pKa_parameters
    .map(p => calculatePKa(p, temperature, ionicStrength, referenceTemperature))
    .sort((a, b) => a - b);
}

/**
 * Predict all chemical shifts for a buffer at given conditions.
 *
 * @param {Object} buffer - Buffer object from database
 * @param {number} pH - The pH value
 * @param {number} temperature - Temperature (K)
 * @param {number} ionicStrength - Ionic strength (M)
 * @param {Object} sample - Sample object for reference conditions
 * @param {Object} referenceOffsets - Object mapping nucleus -> reference offset (ppm) to subtract
 * @returns {Object} Object mapping nucleus -> array of {resonance_id, shift}
 */
export function predictBufferShifts(buffer, pH, temperature, ionicStrength, sample, referenceOffsets = {}) {
  const refTemp = sample?.reference_temperature_K ?? 298.15;
  const refIonic = sample?.reference_ionic_strength_M ?? 0;

  const pKaValues = getBufferPKaValues(buffer, temperature, ionicStrength, refTemp);
  const predictions = {};

  for (const [nucleus, resonances] of Object.entries(buffer.chemical_shifts)) {
    const refOffset = referenceOffsets[nucleus] ?? 0;
    predictions[nucleus] = resonances.map(resonance => ({
      resonance_id: resonance.resonance_id,
      description: resonance.description,
      shift: predictShift(resonance, pKaValues, pH, temperature, ionicStrength, refTemp, refIonic) + refOffset
    }));
  }

  return predictions;
}

/**
 * Calculate derivative of shift with respect to pH (for uncertainty propagation).
 * Uses numerical differentiation.
 *
 * @param {Object} resonance - Resonance object from database
 * @param {Array<number>} pKaValues - Corrected pKa values
 * @param {number} pH - The pH value
 * @param {number} temperature - Temperature (K)
 * @param {number} ionicStrength - Ionic strength (M)
 * @param {number} referenceTemperature - Reference temperature (K)
 * @param {number} referenceIonicStrength - Reference ionic strength (M)
 * @returns {number} dδ/dpH
 */
function dShiftDpH(resonance, pKaValues, pH, temperature, ionicStrength, refTemp, refIonic) {
  const delta = 0.001;
  const shiftPlus = predictShift(resonance, pKaValues, pH + delta, temperature, ionicStrength, refTemp, refIonic);
  const shiftMinus = predictShift(resonance, pKaValues, pH - delta, temperature, ionicStrength, refTemp, refIonic);
  return (shiftPlus - shiftMinus) / (2 * delta);
}

/**
 * Predict chemical shift with uncertainty propagation from database parameters.
 *
 * Propagates uncertainties from:
 * - pKa values
 * - Limiting shifts
 * - Temperature coefficients
 * - Ionic strength coefficients
 *
 * Uses linear error propagation: σ² = Σ(∂f/∂x_i)² × σ²_xi
 *
 * @param {Object} resonance - Resonance object from database
 * @param {Object} buffer - Buffer object (for pKa uncertainties)
 * @param {Array<number>} pKaValues - Corrected pKa values at current conditions
 * @param {number} pH - The pH value
 * @param {number} temperature - Temperature (K)
 * @param {number} ionicStrength - Ionic strength (M)
 * @param {number} referenceTemperature - Reference temperature (K)
 * @param {number} referenceIonicStrength - Reference ionic strength (M)
 * @returns {Object} { shift, uncertainty }
 */
export function predictShiftWithUncertainty(
  resonance,
  buffer,
  pKaValues,
  pH,
  temperature,
  ionicStrength,
  referenceTemperature = 298.15,
  referenceIonicStrength = 0
) {
  const shift = predictShift(
    resonance, pKaValues, pH, temperature, ionicStrength,
    referenceTemperature, referenceIonicStrength
  );

  const fractions = ionisationFractions(pH, pKaValues);
  let varianceTotal = 0;

  // 1. Uncertainty from limiting shifts
  for (const limitingShift of resonance.limiting_shifts) {
    const stateIndex = limitingShift.ionisation_state;
    const fraction = fractions[stateIndex] ?? 0;

    // Uncertainty in the shift value itself
    const shiftUncertainty = getUncertainty(limitingShift.shift_ppm);
    varianceTotal += (fraction * shiftUncertainty) ** 2;

    // Uncertainty from temperature coefficient (if temperature differs from reference)
    const tempCoeffUncertainty = getUncertainty(limitingShift.temperature_coefficient_ppm_per_K ?? 0);
    const tempDiff = temperature - referenceTemperature;
    varianceTotal += (fraction * tempCoeffUncertainty * tempDiff) ** 2;

    // Uncertainty from ionic strength coefficient
    const ionicCoeffUncertainty = getUncertainty(limitingShift.ionic_strength_coefficient_ppm_per_M ?? 0);
    const ionicDiff = ionicStrength - referenceIonicStrength;
    varianceTotal += (fraction * ionicCoeffUncertainty * ionicDiff) ** 2;
  }

  // 2. Uncertainty from pKa values (affects fractions)
  // Use numerical differentiation to get sensitivity to each pKa
  for (let pKaIdx = 0; pKaIdx < buffer.pKa_parameters.length; pKaIdx++) {
    const pKaUncertainty = getUncertainty(buffer.pKa_parameters[pKaIdx].pKa);
    if (pKaUncertainty > 0) {
      // Approximate dShift/dpKa by shifting the pKa
      const delta = 0.01;
      const pKaValuesPlus = [...pKaValues];
      const pKaValuesMinus = [...pKaValues];
      pKaValuesPlus[pKaIdx] += delta;
      pKaValuesMinus[pKaIdx] -= delta;

      const shiftPlus = predictShift(
        resonance, pKaValuesPlus, pH, temperature, ionicStrength,
        referenceTemperature, referenceIonicStrength
      );
      const shiftMinus = predictShift(
        resonance, pKaValuesMinus, pH, temperature, ionicStrength,
        referenceTemperature, referenceIonicStrength
      );

      const dShiftDpKa = (shiftPlus - shiftMinus) / (2 * delta);
      varianceTotal += (dShiftDpKa * pKaUncertainty) ** 2;
    }
  }

  return {
    shift,
    uncertainty: Math.sqrt(varianceTotal)
  };
}

/**
 * Generate chemical shift vs pH curve data for plotting.
 * Includes uncertainty bands and applies reference offset.
 *
 * @param {Object} buffer - Buffer object from database
 * @param {string} nucleus - Nucleus type (e.g., '1H', '19F')
 * @param {number} temperature - Temperature (K)
 * @param {number} ionicStrength - Ionic strength (M)
 * @param {Object} sample - Sample object for reference conditions
 * @param {number} pHMin - Minimum pH for curve
 * @param {number} pHMax - Maximum pH for curve
 * @param {number} pHStep - pH step size
 * @param {number} referenceOffset - Reference offset to subtract from shifts (ppm)
 * @returns {Array<Object>} Array of curve data objects with shifts, uncertainties
 */
export function generateShiftCurves(
  buffer,
  nucleus,
  temperature,
  ionicStrength,
  sample,
  pHMin = 2,
  pHMax = 12,
  pHStep = 0.05,
  referenceOffset = 0
) {
  const refTemp = sample?.reference_temperature_K ?? 298.15;
  const refIonic = sample?.reference_ionic_strength_M ?? 0;

  const pKaValues = getBufferPKaValues(buffer, temperature, ionicStrength, refTemp);
  const resonances = buffer.chemical_shifts[nucleus] ?? [];

  const curves = [];

  for (const resonance of resonances) {
    const pHValues = [];
    const shifts = [];
    const uncertainties = [];

    for (let pH = pHMin; pH <= pHMax; pH += pHStep) {
      pHValues.push(pH);
      const { shift, uncertainty } = predictShiftWithUncertainty(
        resonance, buffer, pKaValues, pH, temperature, ionicStrength, refTemp, refIonic
      );
      // Subtract reference offset from buffer (reference) data
      shifts.push(shift + referenceOffset);
      uncertainties.push(uncertainty);
    }

    curves.push({
      buffer_id: buffer.buffer_id,
      buffer_name: buffer.buffer_name,
      resonance_id: resonance.resonance_id,
      description: resonance.description,
      nucleus,
      pHValues,
      shifts,
      uncertainties,
      // Pre-compute upper and lower bounds for plotting
      shiftsUpper: shifts.map((s, idx) => s + uncertainties[idx]),
      shiftsLower: shifts.map((s, idx) => s - uncertainties[idx])
    });
  }

  return curves;
}
