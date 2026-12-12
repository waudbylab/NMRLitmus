/**
 * End-to-end checks of the pH fit against the calibration's own model.
 */
import { describe, it, expect } from 'vitest';
import { fitWithReassignment } from './fitting.js';
import { predictShift, getBufferPKaValues } from './bufferModel.js';
import { buildReferencingConfig, calculateWaterReference } from '../components/ReferencingPanel.jsx';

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

describe('ambiguous assignments', () => {
  // Two buffers whose 1H resonances both pass through 3.40 ppm, at different pH.
  const make = (id, pKa, acid, base) => ({
    buffer_id: id, buffer_name: id, sample_id: 's', ionisation_states: 2,
    pKa_parameters: [{ pKa_index: 1, pKa: [pKa, 0.01], protonated_charge: 1 }],
    chemical_shifts: { '1H': [{ resonance_id: `H_${id}_1`, limiting_shifts: [
      { ionisation_state: 0, shift_ppm: [acid, 0.001] },
      { ionisation_state: 1, shift_ppm: [base, 0.001] },
    ] }] },
  });
  const two = [make('alpha', 9.5, 3.55, 3.25), make('beta', 5.5, 3.55, 3.10)];
  const cond = { temperature: 298.15, ionicStrength: 0, referenceOffsets: {} };

  it('reports both pH values for one shift that either buffer could explain', () => {
    const r = fitWithReassignment({ '1H': [3.40] }, two, samplesMap, cond, {});
    expect(r.success).toBe(true);
    expect(r.solutions).toBeDefined();
    expect(r.solutions.length).toBe(2);
    const names = r.solutions.map(s => s.result.assignments['1H'][0].buffer_id).sort();
    expect(names).toEqual(['alpha', 'beta']);
    // both solutions really reproduce the shift
    for (const s of r.solutions) expect(Math.abs(s.result.residuals[0])).toBeLessThan(1e-3);
  });

  it('a label after the shift settles it', () => {
    const r = fitWithReassignment({ '1H': [3.40] }, two, samplesMap, cond, { shiftLabels: { '1H': ['beta'] } });
    expect(r.success).toBe(true);
    expect(r.solutions).toBeUndefined();
    expect(r.assignments['1H'][0].buffer_id).toBe('beta');
  });

  it('two consistent shifts are not ambiguous', () => {
    const pKa = getBufferPKaValues(two[0], 298.15, 0);
    const shiftA = predictShift(two[0].chemical_shifts['1H'][0], pKa, 7.0, 298.15, 0);
    const pKb = getBufferPKaValues(two[1], 298.15, 0);
    const shiftB = predictShift(two[1].chemical_shifts['1H'][0], pKb, 7.0, 298.15, 0);
    const r = fitWithReassignment({ '1H': [shiftA, shiftB] }, two, samplesMap, cond, {});
    expect(r.parameters.pH.value).toBeCloseTo(7.0, 2);
    expect(r.solutions).toBeUndefined();
  });
});

describe('referencing without 1H shifts', () => {
  // 19F is referenced from 1H via Xi, so the 1H correction applies even when no
  // 1H shift is entered. Offsets are what the spectrum is out by.
  const cases = [
    ['dss', 0.2, 0.2],
    ['water', 0, -calculateWaterReference(conditions.temperature)],
  ];
  for (const [mode, dssShift, offset] of cases) {
    it(`applies the ${mode} correction to 19F`, () => {
      const ref = buildReferencingConfig(['19F'], mode, dssShift, {}, conditions.temperature);
      const r = fitWithReassignment({ '19F': [shiftAt(7.0) + offset] }, [buffer], samplesMap,
        { ...conditions, referenceOffsets: ref.referenceOffsets },
        { linkedToProton: ref.linkedToProton, protonFrequency: ref.protonFrequency });
      expect(r.success).toBe(true);
      expect(r.parameters.ref_19F_linked.value).toBeCloseTo(offset, 6);
      expect(r.parameters.pH.value).toBeCloseTo(7.0, 3);
    });
  }
});
