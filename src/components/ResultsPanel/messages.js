/**
 * Warnings and errors about a fit, shown in the results and the PDF report.
 */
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

  return { warnings, errors };
}
