/**
 * The JavaScript model must agree with the Python model used for fitting.
 * modelVectors.json is written by analysis/tools/test_vectors.py.
 */
import { describe, it, expect } from 'vitest';
import vectors from './modelVectors.json';
import { apparentPKa, anchorPKa, calculatePKa, ionisationFractions, predictShift } from './bufferModel.js';

describe('agreement with analysis/litmus/model.py', () => {
  it('apparent pKa', () => {
    for (const c of vectors.pKa) {
      expect(apparentPKa(c.params, c.T, c.I, vectors.T0)).toBeCloseTo(c.expected, 10);
    }
  });

  it('anchor table interpolation and extrapolation', () => {
    for (const c of vectors.anchor.cases) {
      const { pKa, extrapolated } = anchorPKa(vectors.anchor.table, c.T, c.I);
      expect(pKa).toBeCloseTo(c.expected, 10);
      expect(extrapolated).toBe(c.extrapolated);
    }
  });

  it('calculatePKa uses the anchor table for the anchor site', () => {
    const c = vectors.anchor.cases[0];
    expect(calculatePKa({ pKa: 0, anchor: vectors.anchor.table }, c.T, c.I)).toBeCloseTo(c.expected, 10);
  });

  it('observed shift in fast exchange', () => {
    for (const c of vectors.shifts) {
      const resonance = { limiting_shifts: c.deltas.map((d, j) => ({ ionisation_state: j, shift_ppm: d })) };
      expect(predictShift(resonance, c.pKas, c.pH, 298.15, 0)).toBeCloseTo(c.expected, 10);
      const f = ionisationFractions(c.pH, c.pKas);
      expect(f.reduce((a, b) => a + b, 0)).toBeCloseTo(1, 12);
    }
  });
});
