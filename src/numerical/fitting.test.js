/**
 * End-to-end checks of the pH fit against the calibration's own model.
 */
import { describe, it, expect } from 'vitest';
import { fitWithReassignment } from './fitting.js';
import { predictShift, getBufferPKaValues } from './bufferModel.js';

// A one-site buffer with one 19F resonance, in the database format.
const buffer = {
  buffer_id: 'test', buffer_name: 'Test', sample_id: 's', ionisation_states: 2,
  pKa_parameters: [{ pKa_index: 1, pKa: [7.3, 0.01], protonated_charge: 0 }],
  chemical_shifts: {
    '19F': [{ resonance_id: 'F_test_1', limiting_shifts: [
      { ionisation_state: 0, shift_ppm: [-120, 0.01] },
      { ionisation_state: 1, shift_ppm: [-130, 0.01] },
    ] }],
  },
};
const samplesMap = new Map([['s', { sample_id: 's', reference_temperature_K: 298.15, reference_ionic_strength_M: 0 }]]);
const conditions = { temperature: 298, ionicStrength: 0.15, referenceOffsets: {} };

function shiftAt(pH) {
  const pKas = getBufferPKaValues(buffer, conditions.temperature, conditions.ionicStrength);
  return predictShift(buffer.chemical_shifts['19F'][0], pKas, pH, conditions.temperature, conditions.ionicStrength);
}

describe('pH fit', () => {
  // pH 7 is the centre of the pH bounds, i.e. zero in the optimiser's logit
  // space, where a proportional initial simplex used to give no step at all.
  for (const truePH of [7.0, 7.037, 6.5, 8.2]) {
    it(`recovers pH ${truePH} from one shift exactly`, () => {
      const r = fitWithReassignment({ '19F': [shiftAt(truePH)] }, [buffer], samplesMap, conditions, {});
      expect(r.success).toBe(true);
      expect(r.parameters.pH.value).toBeCloseTo(truePH, 3);
      expect(Math.abs(r.residuals[0])).toBeLessThan(1e-3);
      expect(r.statistics.degreesOfFreedom).toBe(0);
      expect(r.statistics.reducedChiSquared).toBeNull();
    });
  }
});
