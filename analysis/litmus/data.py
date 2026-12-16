"""Domain types and the readers that build them from the files in data/.

data/buffers/<key>.toml      one buffer: identity, charge, rough pKa and priors, resonances
data/anchors/<solvent>.toml  the anchor pKa as a table of (T, I, pKa)
data/datasets/<name>/        dataset.toml plus peaktrack1d output folders
"""
import csv
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from .model import davies

NUCLEUS_OF_PREFIX = {"H": "1H", "F": "19F", "P": "31P"}


def canonical(label):
    """Peak labels may use '-' or '_' as separators; compare them with '_'."""
    return label.replace("-", "_")


# ---------------------------------------------------------------------------
# Buffers
# ---------------------------------------------------------------------------

@dataclass
class Resonance:
    label: str
    buffer: str          # buffer key
    nucleus: str         # "1H", "19F", "31P"
    description: str = ""


SITE_TERMS = ("pKa0", "dH", "dCp", "b")

# Keys of the prior centres and widths of each site term in a buffer file.
PRIOR_KEYS = {"pKa0": ("rough_pKa", "rough_pKa_err"), "dH": ("rough_dH", "rough_dH_err"),
              "dCp": ("rough_dCp", "rough_dCp_err"), "b": ("rough_b", "rough_b_err")}


@dataclass
class Buffer:
    key: str
    name: str
    smiles: str
    charge: int                  # charge of the fully protonated form
    rough_pka: list              # ascending
    priors: dict                 # term -> (centres, widths), one entry per site
    resonances: dict             # label -> Resonance
    notes: str = ""

    @property
    def nsites(self):
        return len(self.rough_pka)

    def site_charge(self, site):
        """Charge of the protonated form of site 1, 2, ..."""
        return self.charge - (site - 1)

    def prior(self, term, site):
        """(centre, width) of the prior on a term (pKa0, dH, dCp, b) of site 1, 2, ..."""
        centres, widths = self.priors[term]
        return centres[site - 1], widths[site - 1]


def read_buffer(path, widths):
    """Read one buffer file. widths gives the default prior width of each site term."""
    path = Path(path)
    d = tomllib.load(open(path, "rb"))
    key = path.stem
    rough = list(d["rough_pKa"])
    if rough != sorted(rough):
        raise ValueError(f"{path}: rough_pKa must be in ascending order")
    priors = {}
    for term in SITE_TERMS:
        centre_key, width_key = PRIOR_KEYS[term]
        centres = list(d.get(centre_key, [0.0] * len(rough)))
        spread = list(d.get(width_key, [widths[term]] * len(rough)))
        for k, v in ((centre_key, centres), (width_key, spread)):
            if len(v) != len(rough):
                raise ValueError(f"{path}: {k} must have one entry per pKa")
        if any(w <= 0 for w in spread):
            raise ValueError(f"{path}: {width_key} must be positive")
        priors[term] = (centres, spread)
    resonances = {}
    for label, r in d.get("resonances", {}).items():
        prefix, middle = canonical(label).split("_")[:2]
        if middle != key:
            raise ValueError(f"{path}: resonance {label} does not name buffer {key}")
        if NUCLEUS_OF_PREFIX.get(prefix) != r["nucleus"]:
            raise ValueError(f"{path}: resonance {label} prefix does not match nucleus {r['nucleus']}")
        resonances[canonical(label)] = Resonance(canonical(label), key, r["nucleus"], r.get("description", ""))
    return Buffer(key, d["name"], d["smiles"], d["protonated_charge"], rough, priors,
                  resonances, d.get("notes", ""))


def read_buffers(folder, widths):
    return {b.key: b for b in (read_buffer(p, widths) for p in sorted(Path(folder).glob("*.toml")))}


# ---------------------------------------------------------------------------
# Anchor
# ---------------------------------------------------------------------------

@dataclass
class Anchor:
    solvent: str
    buffer: str
    site: int
    source: str
    temperatures: np.ndarray     # sorted, K
    ionic_strengths: np.ndarray  # sorted, M
    pka_table: np.ndarray        # temperatures x ionic strengths

    def pka(self, T, I):
        """Anchor pKa at (T, I), linear in 1/T and in D(I) between table rows.

        Returns (pKa, extrapolated), where extrapolated is True if (T, I) lies
        outside the table.
        """
        # 1/T falls as T rises, so reverse the temperature axis to keep it ascending
        xs, p = 1 / self.temperatures[::-1], self.pka_table[::-1, :]
        ys = davies(self.ionic_strengths)
        i, u = _cell(xs, 1 / T)
        j, v = _cell(ys, davies(I))
        if len(xs) == 1 and len(ys) == 1:
            value = p[0, 0]
        elif len(xs) == 1:
            value = (1 - v) * p[0, j] + v * p[0, j + 1]
        elif len(ys) == 1:
            value = (1 - u) * p[i, 0] + u * p[i + 1, 0]
        else:
            value = ((1 - u) * (1 - v) * p[i, j] + u * (1 - v) * p[i + 1, j]
                     + (1 - u) * v * p[i, j + 1] + u * v * p[i + 1, j + 1])
        extrapolated = not (self.temperatures.min() <= T <= self.temperatures.max()
                            and self.ionic_strengths.min() <= I <= self.ionic_strengths.max())
        return float(value), extrapolated


def _cell(grid, x):
    """Index i of the interval of an ascending grid used for x, and the fraction
    u of the way from grid[i] to grid[i + 1]. Outside the grid the end interval
    is used and u falls outside [0, 1], giving linear extrapolation."""
    if len(grid) == 1:
        return 0, 0.0
    i = int(np.clip(np.searchsorted(grid, x) - 1, 0, len(grid) - 2))
    return i, (x - grid[i]) / (grid[i + 1] - grid[i])


def read_anchor(path):
    path = Path(path)
    d = tomllib.load(open(path, "rb"))
    rows = np.array(d["rows"], dtype=float)
    Ts, Is = np.unique(rows[:, 0]), np.unique(rows[:, 1])
    table = np.full((len(Ts), len(Is)), np.nan)
    for T, I, pka in rows:
        table[np.searchsorted(Ts, T), np.searchsorted(Is, I)] = pka
    if np.isnan(table).any():
        raise ValueError(f"{path}: rows must form a full grid of temperatures and ionic strengths")
    return Anchor(path.stem, d["buffer"], d["site"], d.get("source", ""), Ts, Is, table)


# ---------------------------------------------------------------------------
# Datasets and blocks
# ---------------------------------------------------------------------------

@dataclass
class Block:
    dataset: str
    temperature: float
    ionic_strength: float
    samples: list            # sample numbers, in spectrum order
    shifts: dict             # label -> array of shifts, one per spectrum (nan = missing)
    nucleus: dict            # label -> nucleus
    nominal_pH: np.ndarray   # peaktrack coordinate (the electrode reading): start and restraint centre
    exclude: list = field(default_factory=list)
    electrode_pH: object = None  # optional meter readings, one per spectrum, for plots only

    @property
    def name(self):
        return f"{self.dataset} {self.temperature:g} K {self.ionic_strength:g} M"

    def excluded(self, label, sample):
        """An exclude entry applies to a peak (label), a sample (sample), a list of
        samples (samples), or any combination; missing keys match everything."""
        for e in self.exclude:
            if "label" in e and canonical(e["label"]) != label:
                continue
            if "sample" in e and e["sample"] != sample:
                continue
            if "samples" in e and sample not in e["samples"]:
                continue
            return True
        return False


@dataclass
class Dataset:
    name: str
    solvent: str
    metadata: dict
    blocks: list


def read_peaktrack(folder):
    """Read referencedshifts.csv from a peaktrack1d output folder.

    Returns (nucleus, nominal_pH, {label: shifts}). Multiplet lines label[j] are
    averaged into one centre shift; a centre is missing if any of its lines is.
    The reference peak is dropped. Referencing is checked from the header.
    """
    path = Path(folder) / "referencedshifts.csv"
    header, rows = [], []
    with open(path, newline="") as f:
        for line in f:
            if line.startswith("#"):
                header.append(line.lstrip("#").strip().rstrip(","))
            else:
                rows.append(line)
    table = list(csv.reader(rows))
    columns, data = table[0], table[1:]

    nucleus = next(h.split(":", 1)[1].strip() for h in header if h.startswith("Nucleus:"))
    referencing = [h for h in header if h.startswith("Referenced")]
    if not referencing:
        raise ValueError(f"{path}: no referencing information in the header")
    if nucleus == "1H":
        reference = referencing[0].split("Referenced to ", 1)[1].split(",")[0].strip()
        if "placed at 0.0 ppm" not in referencing[0]:
            raise ValueError(f"{path}: 1H must be referenced to DSS at 0.0 ppm")
    else:
        reference = None
        if "Xi" not in referencing[0]:
            raise ValueError(f"{path}: {nucleus} must be referenced indirectly via Xi")

    def column(name):
        k = columns.index(name)
        return np.array([float(r[k]) if r[k] not in ("NA", "") else np.nan for r in data])

    nominal = column("Nominal pH") if "Nominal pH" in columns else np.full(len(data), np.nan)

    lines = {}
    for name in columns:
        if not name.endswith(" (ppm)"):
            continue
        label = canonical(name[: -len(" (ppm)")].split("[")[0])
        if label == canonical(reference or ""):
            continue
        lines.setdefault(label, []).append(column(name))
    shifts = {label: np.mean(np.vstack(ls), axis=0) for label, ls in lines.items()}
    return nucleus, nominal, shifts


def read_dataset(folder, buffers):
    folder = Path(folder)
    meta = tomllib.load(open(folder / "dataset.toml", "rb"))
    problems = []
    blocks = []
    for b in meta["block"]:
        shifts, nucleus, nominal, nspectra = {}, {}, None, None
        for sub in b["shifts"]:
            nuc, nom, s = read_peaktrack(folder / sub)
            n = len(nom)
            if nspectra is not None and n != nspectra:
                problems.append(f"{sub}: {n} spectra, but other nuclei in this block have {nspectra}")
            nspectra = n
            nominal = nom if nominal is None else nominal
            for label, values in s.items():
                key = label.split("_")[1] if "_" in label else None
                if key not in buffers or label not in buffers[key].resonances:
                    problems.append(f"{sub}: peak {label} is not defined in data/buffers")
                    continue
                if buffers[key].resonances[label].nucleus != nuc:
                    problems.append(f"{sub}: peak {label} is defined as {buffers[key].resonances[label].nucleus}, file is {nuc}")
                shifts[label], nucleus[label] = values, nuc
        samples = list(b.get("samples", range(1, nspectra + 1)))
        if len(samples) != nspectra:
            problems.append(f"block at {b['temperature_K']} K: {len(samples)} samples listed for {nspectra} spectra")
        electrode = np.array(b["electrode_pH"], dtype=float) if "electrode_pH" in b else None
        if electrode is not None and len(electrode) != nspectra:
            problems.append(f"block at {b['temperature_K']} K: {len(electrode)} electrode readings for {nspectra} spectra")
        elif electrode is not None:
            # without a "Nominal pH" column, start the fit from the meter readings
            nominal = np.where(np.isfinite(nominal), nominal, electrode)
        blocks.append(Block(folder.name, float(b["temperature_K"]), float(b["ionic_strength_M"]),
                            samples, shifts, nucleus, nominal, b.get("exclude", []), electrode))
    if problems:
        raise ValueError(f"{folder}:\n  " + "\n  ".join(problems))
    return Dataset(folder.name, meta["solvent"], meta, blocks)


def read_datasets(folder, buffers):
    return [read_dataset(p.parent, buffers) for p in sorted(Path(folder).glob("*/dataset.toml"))]
