import { collectMessages } from './messages';

/**
 * WarningsDisplay component.
 * Shows validation warnings and errors.
 */
export function WarningsDisplay({ result, validation }) {
  const { warnings, errors } = collectMessages(result, validation);

  if (errors.length === 0 && warnings.length === 0) {
    return null;
  }

  return (
    <div className="warnings-display">
      {errors.length > 0 && (
        <div className="error-section">
          <h4>Errors</h4>
          <ul>
            {errors.map((error, i) => (
              <li key={i} className="error-item">{error}</li>
            ))}
          </ul>
        </div>
      )}

      {warnings.length > 0 && (
        <div className="warning-section">
          <h4>Warnings</h4>
          <ul>
            {warnings.map((warning, i) => (
              <li key={i} className="warning-item">{warning}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default WarningsDisplay;
