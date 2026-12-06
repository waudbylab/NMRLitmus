/**
 * PDF report of a pH measurement.
 *
 * jsPDF's built-in fonts only cover Latin-1, so nucleus labels are drawn with
 * a raised, smaller mass number rather than with Unicode superscripts, and no
 * arrows or other symbols outside Latin-1 are used. Plots are exported from
 * Plotly at a fixed size (no toolbar) rather than screenshotted from the page.
 */
import { jsPDF } from 'jspdf';
import Plotly from 'plotly.js-dist-min';
import { describeSolutions } from './messages';

const PAGE = { width: 210, height: 297, margin: 18 };
const CONTENT = PAGE.width - 2 * PAGE.margin;
const INK = [33, 37, 41];
const MUTED = [108, 117, 125];
const ACCENT = [124, 58, 237];
const RULE = [222, 226, 230];
const WARN = [180, 83, 9];
const SITE = 'waudbylab.github.io/NMRLitmus';
const PLOT = { width: 900, height: 480 };  // px; two plots fit on a page

const SOLVENTS = { D2O: '100% D2O', H2O: 'H2O (with up to 10% D2O)' };

function setText(doc, size, colour = INK, style = 'normal') {
  doc.setFont('helvetica', style);
  doc.setFontSize(size);
  doc.setTextColor(...colour);
}

/** Draw a nucleus label such as 19F with a superscript mass number; returns its width (mm). */
function drawNucleus(doc, nucleus, x, y, size) {
  const mass = nucleus.match(/^\d+/)?.[0] ?? '';
  const element = nucleus.slice(mass.length);
  doc.setFontSize(size * 0.65);
  doc.text(mass, x, y - size * 0.12);
  const w1 = doc.getTextWidth(mass);
  doc.setFontSize(size);
  doc.text(element, x + w1, y);
  return w1 + doc.getTextWidth(element);
}

/** Text that may contain nucleus labels (e.g. "Linked to 1H"): draws them with superscripts. */
function drawRich(doc, text, x, y, size) {
  const parts = text.split(/(\b(?:1H|13C|15N|19F|31P)\b)/);
  let cx = x;
  for (const part of parts) {
    if (!part) continue;
    if (/^(1H|13C|15N|19F|31P)$/.test(part)) {
      cx += drawNucleus(doc, part, cx, y, size);
    } else {
      doc.setFontSize(size);
      doc.text(part, cx, y);
      cx += doc.getTextWidth(part);
    }
  }
  return cx - x;
}

function fmt(value, digits) {
  return value == null || Number.isNaN(value) ? '-' : value.toFixed(digits);
}

function signed(value, digits) {
  if (value == null) return '-';
  return (value >= 0 ? '+' : '') + value.toFixed(digits);
}

/** Keeps track of the vertical position and starts new pages. */
class Cursor {
  constructor(doc) { this.doc = doc; this.y = PAGE.margin; }
  need(height) {
    if (this.y + height > PAGE.height - PAGE.margin - 8) {
      this.doc.addPage();
      this.y = PAGE.margin;
    }
  }
  heading(text) {
    this.need(14);
    this.y += 4;
    setText(this.doc, 11, ACCENT, 'bold');
    this.doc.text(text.toUpperCase(), PAGE.margin, this.y);
    this.y += 2;
    this.doc.setDrawColor(...RULE);
    this.doc.setLineWidth(0.3);
    this.doc.line(PAGE.margin, this.y, PAGE.margin + CONTENT, this.y);
    this.y += 5;
  }
}

/** A simple table: columns = [{ title, width, align, render(row, x, y) | key }]. */
function table(cursor, columns, rows) {
  const doc = cursor.doc;
  const rowHeight = 6.5;
  const header = () => {
    cursor.need(rowHeight * 2);
    setText(doc, 8, MUTED, 'bold');
    let x = PAGE.margin;
    for (const c of columns) {
      const tx = c.align === 'right' ? x + c.width - 1 : x + 1;
      doc.text(c.title, tx, cursor.y, { align: c.align === 'right' ? 'right' : 'left' });
      x += c.width;
    }
    cursor.y += 2;
    doc.setDrawColor(...RULE);
    doc.line(PAGE.margin, cursor.y, PAGE.margin + CONTENT, cursor.y);
    cursor.y += rowHeight - 1.5;
  };
  header();
  for (const row of rows) {
    if (cursor.y + rowHeight > PAGE.height - PAGE.margin - 8) {
      doc.addPage();
      cursor.y = PAGE.margin;
      header();
    }
    let x = PAGE.margin;
    for (const c of columns) {
      setText(doc, 9, row.colour ?? INK);
      if (c.render) {
        c.render(row, x + 1, cursor.y);
      } else {
        const tx = c.align === 'right' ? x + c.width - 1 : x + 1;
        doc.text(String(row[c.key] ?? ''), tx, cursor.y, { align: c.align === 'right' ? 'right' : 'left' });
      }
      x += c.width;
    }
    cursor.y += rowHeight;
  }
}

function referencingText(nucleus, info) {
  const offset = info.fittedReferenceOffsets?.[nucleus];
  if (nucleus === '1H') {
    if (info.protonReferencing === 'dss') return `DSS at ${fmt(info.dssShift ?? 0, 3)} ppm`;
    if (info.protonReferencing === 'water') return `water signal, offset ${signed(offset ?? 0, 3)} ppm (fixed)`;
    return `floating, fitted offset ${signed(offset ?? 0, 3)} ppm`;
  }
  if (info.protonReferencing === 'floating') return `floating, fitted offset ${signed(offset ?? 0, 3)} ppm`;
  return `linked to 1H via Xi, offset ${signed(offset ?? 0, 3)} ppm`;
}

async function plotImage(nucleus) {
  const el = document.querySelector(`.chemical-shift-plot[data-nucleus="${nucleus}"] .js-plotly-plot`);
  if (!el) return null;
  return Plotly.toImage(el, { format: 'png', width: PLOT.width, height: PLOT.height, scale: 2 });
}

/**
 * Build the report.
 * @returns {Promise<jsPDF>}
 */
export async function buildReport({
  result, conditions, buffers, samplesMap, nuclei, referencingInfo, warnings, database,
}) {
  const doc = new jsPDF({ unit: 'mm', format: 'a4' });
  const cursor = new Cursor(doc);
  const M = PAGE.margin;
  const solvent = samplesMap.get(buffers[0]?.sample_id)?.solvent;

  // -- title --------------------------------------------------------------------
  setText(doc, 20, INK, 'bold');
  doc.text('NMRLitmus', M, cursor.y + 4);
  const titleWidth = doc.getTextWidth('NMRLitmus');
  setText(doc, 12, MUTED);
  doc.text('pH from NMR chemical shifts', M + titleWidth + 4, cursor.y + 4);
  setText(doc, 8, MUTED);
  doc.text(new Date().toLocaleString('en-GB'), M + CONTENT, cursor.y + 4, { align: 'right' });
  cursor.y += 12;

  // -- result box ---------------------------------------------------------------
  const p = result.parameters;
  doc.setFillColor(245, 243, 255);
  doc.setDrawColor(...ACCENT);
  doc.setLineWidth(0.4);
  doc.roundedRect(M, cursor.y, CONTENT, 30, 2, 2, 'FD');
  setText(doc, 9, ACCENT, 'bold');
  doc.text('pH', M + 6, cursor.y + 8);
  const ambiguous = describeSolutions(result);
  if (ambiguous) {
    // several pH values explain the shifts: list them, no single answer
    setText(doc, 9, WARN, 'bold');
    doc.text('AMBIGUOUS', M + 14, cursor.y + 8);
    setText(doc, 15, INK, 'bold');
    doc.text(ambiguous.solutions.map(x => x.pH.toFixed(2)).join('  or  '), M + 6, cursor.y + 18);
    setText(doc, 8, MUTED);
    doc.text(doc.splitTextToSize('See Warnings. Label shifts to fix the assignment.', 80), M + 6, cursor.y + 24);
  }
  setText(doc, 26, INK, 'bold');
  const value = ambiguous ? '' : p.pH.value.toFixed(2);
  doc.text(value, M + 6, cursor.y + 20);
  const vw = doc.getTextWidth(value);
  if (!ambiguous && p.pH.uncertainty != null) {
    setText(doc, 14, MUTED);
    doc.text(`± ${p.pH.uncertainty.toFixed(2)}`, M + 8 + vw, cursor.y + 20);
  }
  const T = p.temperature ? `${fmt(p.temperature.value, 1)} ± ${fmt(p.temperature.uncertainty, 1)} K (fitted)` : `${fmt(conditions.temperature, 1)} K`;
  const I = p.ionicStrength ? `${fmt(p.ionicStrength.value, 3)} ± ${fmt(p.ionicStrength.uncertainty, 3)} M (fitted)` : `${fmt(conditions.ionicStrength, 3)} M`;
  const lines = [
    ['Solvent', SOLVENTS[solvent] ?? solvent ?? '-'],
    ['Temperature', T],
    ['Ionic strength', I],
  ];
  let ly = cursor.y + 9;
  for (const [k, v] of lines) {
    setText(doc, 9, MUTED);
    doc.text(k, M + 92, ly);
    setText(doc, 9, INK);
    doc.text(v, M + 120, ly);
    ly += 6;
  }
  cursor.y += 36;

  // -- warnings -----------------------------------------------------------------
  if (warnings.length > 0) {
    cursor.heading('Warnings');
    for (const w of warnings) {
      const wrapped = doc.splitTextToSize(w.replace(/χ²/g, 'chi2'), CONTENT - 6);
      cursor.need(wrapped.length * 4.5);
      setText(doc, 9, WARN);
      doc.text('!', M + 1, cursor.y);
      doc.text(wrapped, M + 6, cursor.y);
      cursor.y += wrapped.length * 4.5 + 1;
    }
  }

  // -- peaks --------------------------------------------------------------------
  cursor.heading('Peaks');
  const detailed = new Map((result.residualsDetailed ?? []).map(r => [`${r.nucleus}:${r.observed.toFixed(4)}`, r]));
  const rows = [];
  for (const nucleus of nuclei) {
    for (const a of result.assignments?.[nucleus] ?? []) {
      const d = detailed.get(`${nucleus}:${a.observed_shift.toFixed(4)}`);
      rows.push({
        nucleus,
        observed: fmt(a.observed_shift, 3),
        buffer: a.assigned ? a.buffer_name : 'unassigned',
        resonance: a.assigned ? a.resonance_id : '',
        predicted: a.assigned ? fmt(a.predicted_shift, 3) : '-',
        residual: a.assigned ? signed(1000 * a.residual, 1) : '-',
        colour: a.assigned ? (d && Math.abs(d.zScore) > 2 ? WARN : INK) : MUTED,
      });
    }
  }
  table(cursor, [
    { title: 'NUCLEUS', width: 20, render: (r, x, y) => drawNucleus(doc, r.nucleus, x, y, 9) },
    { title: 'OBSERVED (ppm)', width: 30, align: 'right', key: 'observed' },
    { title: 'ASSIGNED TO', width: 56, key: 'buffer' },
    { title: 'RESONANCE', width: 30, key: 'resonance' },
    { title: 'PREDICTED (ppm)', width: 20, align: 'right', key: 'predicted' },
    { title: 'RES. (ppb)', width: 18, align: 'right', key: 'residual' },
  ], rows);
  const s = result.statistics;
  cursor.y += 1;
  setText(doc, 8, MUTED);
  doc.text(`${s.nObservations} shifts, ${s.nParameters} fitted parameter${s.nParameters === 1 ? '' : 's'}; ` +
    `RMS residual ${fmt(1000 * s.rmsd, 1)} ppb.`, M, cursor.y);
  cursor.y += 4;

  // -- referencing --------------------------------------------------------------
  cursor.heading('Referencing');
  for (const nucleus of nuclei) {
    cursor.need(6);
    setText(doc, 9, INK);
    drawNucleus(doc, nucleus, M + 1, cursor.y, 9);
    drawRich(doc, referencingText(nucleus, referencingInfo), M + 21, cursor.y, 9);
    cursor.y += 5.5;
  }

  // -- plots --------------------------------------------------------------------
  const images = [];
  for (const nucleus of nuclei) {
    try {
      const img = await plotImage(nucleus);
      if (img) images.push([nucleus, img]);
    } catch (err) {
      console.warn(`Could not export the ${nucleus} plot:`, err);
    }
  }
  if (images.length > 0) {
    const w = CONTENT;
    const h = w * PLOT.height / PLOT.width;
    for (const [nucleus, img] of images) {
      cursor.need(h + (img === images[0][1] ? 22 : 8));
      if (img === images[0][1]) cursor.heading('Shift against pH');
      setText(doc, 9, MUTED, 'bold');
      drawNucleus(doc, nucleus, M, cursor.y, 9);
      cursor.y += 2;
      doc.addImage(img, 'PNG', M, cursor.y, w, h, undefined, 'FAST');
      cursor.y += h + 4;
    }
  }

  // -- calibration --------------------------------------------------------------
  cursor.heading('Calibration');
  const sample = samplesMap.get(buffers[0]?.sample_id);
  const authors = (sample?.authors ?? []).map(a => a.name).join(', ');
  const calib = [
    `Indicators: ${buffers.map(b => b.buffer_name).join(', ')}.`,
    `Calibration: NMRLitmus ${SOLVENTS[solvent] ?? solvent ?? ''}, database ${database?.database_version ?? '?'}` +
      (database?.last_updated ? ` (${database.last_updated.slice(0, 10)})` : '') + '.',
    authors ? `Data: ${authors}.` : '',
    `Method and data: https://${SITE}`,
  ].filter(Boolean);
  setText(doc, 9, INK);
  for (const line of calib) {
    const wrapped = doc.splitTextToSize(line, CONTENT);
    cursor.need(wrapped.length * 4.5);
    doc.text(wrapped, M, cursor.y);
    cursor.y += wrapped.length * 4.5 + 0.5;
  }

  // -- footer on every page -----------------------------------------------------
  const pages = doc.getNumberOfPages();
  for (let i = 1; i <= pages; i++) {
    doc.setPage(i);
    setText(doc, 7.5, MUTED);
    doc.text(SITE, M, PAGE.height - 10);
    doc.text(`${i} / ${pages}`, M + CONTENT, PAGE.height - 10, { align: 'right' });
  }
  return doc;
}
