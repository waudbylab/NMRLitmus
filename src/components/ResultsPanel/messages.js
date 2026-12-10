/**
 * Warnings and errors about a fit, shown in the results and the PDF report.
 */

/** Short label that picks out a resonance's buffer in the shift box, e.g. H_glycine -> "glycine". */
function bufferKey(resonanceId) {
  return resonanceId.split('_')[1] ?? resonanceId;
}

/**
 * When several pH values explain the shifts (result.solutions), describe each
 * by the assignments that differ between them.
 * @returns {null | { solutions: Array<{pH, uncertainty, because: string[]}>, example: string }}
 */
export function describeSolutions(result) {
  const solutions = result?.solutions;
  if (!solutions || solutions.length < 2) return null;
  const assigned = s => {
    const m = new Map();
    for (const [nucleus, list] of Object.entries(s.result.assignments ?? {})) {
      for (const a of list) if (a.assigned) m.set(`${nucleus}|${a.observed_shift.toFixed(3)}`, a);
    }
    return m;
  };
  const maps = solutions.map(assigned);
  const keys = [...new Set(maps.flatMap(m => [...m.keys()]))];
  const differing = keys.filter(k => new Set(maps.map(m => m.get(k)?.resonance_id ?? '-')).size > 1);
  const described = solutions.map((s, i) => ({
    pH: s.pH,
    uncertainty: s.uncertainty,
    because: differing.map(k => {
      const a = maps[i].get(k);
      return `${k.split('|')[1]} ppm is ${a.buffer_name} (${a.resonance_id})`;
    }),
  }));
  const first = differing[0];
  const example = first
    ? `${first.split('|')[1]} ${bufferKey(maps[0].get(first).resonance_id)}`
    : '';
  return { solutions: described, example };
}

export function collectMessages(result, validation) {
  const warnings = [];
  const errors = [];

  // Collect errors
  if (!result?.success && result?.error) {
    errors.push(result.error);
  }

  if (validation) {
    // Parameter validation issues
    if (validation.issues) {
      for (const issue of validation.issues) {
        errors.push(issue.message);
      }
    }

    // Warnings
    if (validation.warnings) {
      warnings.push(...validation.warnings);
    }
  }

  // Check for outliers in residuals
  if (validation?.residualCheck?.hasOutliers) {
    for (const outlier of validation.residualCheck.outliers) {
      warnings.push(
        `Large residual for ${outlier.buffer_name} ${outlier.resonance_id}: ` +
        `${outlier.residual.toFixed(3)} ppm (z = ${outlier.zScore.toFixed(1)})`
      );
    }
  }

  // Check for high reduced chi-square
  if (result?.statistics?.reducedChiSquared > 2) {
    warnings.push(
      `High reduced χ² (${result.statistics.reducedChiSquared.toFixed(2)}) suggests poor fit quality or underestimated uncertainties`
    );
  }

  // Include fitting warnings (e.g., parameters disabled due to insufficient DoF)
  if (result?.warnings) {
    warnings.push(...result.warnings);
  }

  const ambiguous = describeSolutions(result);
  if (ambiguous) {
    const options = ambiguous.solutions
      .map(s => `pH ${s.pH.toFixed(2)} if ${s.because.join(' and ')}`)
      .join('; ');
    warnings.unshift(
      `Ambiguous: more than one pH explains these shifts (${options}). ` +
      `Add a label after a shift to fix its assignment, e.g. "${ambiguous.example}".`
    );
  }

  return { warnings, errors };
}
