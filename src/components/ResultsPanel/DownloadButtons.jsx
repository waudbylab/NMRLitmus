import { buildReport } from './pdfReport';
import { collectMessages } from './messages';
import { useDatabase } from '../DatabaseLoader';

/**
 * Generate JSON data for download.
 */
function generateJSON(result, conditions, buffers, observedShifts, referencingInfo) {
  return JSON.stringify({
    timestamp: new Date().toISOString(),
    input: {
      conditions,
      observedShifts,
      referencing: referencingInfo,
      buffers: buffers.map(b => ({
        buffer_id: b.buffer_id,
        buffer_name: b.buffer_name
      }))
    },
    output: result.success ? {
      parameters: result.parameters,
      conditions: result.conditions,
      statistics: result.statistics,
      assignments: result.assignments
    } : {
      error: result.error
    }
  }, null, 2);
}

/**
 * DownloadButtons component.
 * Buttons to download results in various formats.
 */
export function DownloadButtons({
  result,
  validation,
  conditions,
  buffers,
  samplesMap,
  observedShifts,
  nuclei,
  protonReferencing,
  dssShift,
  fittedReferenceOffsets
}) {
  const { database } = useDatabase();

  if (!result) {
    return null;
  }

  const referencingInfo = {
    protonReferencing,
    dssShift,
    fittedReferenceOffsets
  };

  const downloadJSON = () => {
    const json = generateJSON(result, conditions, buffers, observedShifts, referencingInfo);
    const blob = new Blob([json], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'nmr-ph-results.json';
    a.click();
    URL.revokeObjectURL(url);
  };

  const downloadPDF = async () => {
    try {
      const { warnings } = collectMessages(result, validation);
      const doc = await buildReport({
        result, conditions, buffers, samplesMap, nuclei, referencingInfo, warnings, database,
      });
      doc.save('nmr-ph-report.pdf');
    } catch (err) {
      console.error('PDF generation failed:', err);
      alert('Failed to generate PDF. Please try again.');
    }
  };

  const downloadCitations = () => {
    const citations = buffers.map(buffer => {
      const sample = samplesMap.get(buffer.sample_id);
      const authors = sample?.authors?.map(a => a.name).join(', ') || 'Unknown';
      const date = sample?.date_measured ? new Date(sample.date_measured).getFullYear() : 'n.d.';
      return `${authors} (${date}). ${buffer.buffer_name} buffer parameters. ${buffer.buffer_id}`;
    }).join('\n\n');

    const blob = new Blob([citations], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'nmr-buffer-citations.txt';
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div className="download-buttons">
      <h3>Download Results</h3>
      <div className="button-group">
        <button onClick={downloadPDF} type="button" className="download-button">
          PDF Report
        </button>
        <button onClick={downloadJSON} type="button" className="download-button">
          JSON Data
        </button>
        <button onClick={downloadCitations} type="button" className="download-button">
          Citations
        </button>
      </div>
    </div>
  );
}

export default DownloadButtons;
