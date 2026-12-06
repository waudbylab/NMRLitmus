"""The physical model.

Every function here is a plain function of numbers or numpy arrays, so each
equation can be read and checked on its own.

Conventions
-----------
* A buffer with m pKa values has m + 1 ionisation states, numbered 0 (most
  protonated) to m (least protonated). pKa values are in ascending order.
* pH is the operational (electrode) scale, so pKa values are mixed constants:
  pKa' = -log10(a_H [A]/[HA]).
* z is the charge of the protonated form of the site being considered.
* Energies are in kJ/mol, temperatures in K, ionic strength in mol/L.
"""
import numpy as np

R = 8.314462618e-3  # gas constant, kJ mol-1 K-1
LN10 = np.log(10.0)


# ---------------------------------------------------------------------------
# Temperature and ionic-strength dependence of a pKa
# ---------------------------------------------------------------------------

def debye_huckel_A(T):
    """Debye-Huckel constant A for water as a function of temperature (K)."""
    t = T - 273.15
    return 0.4918 + 6.6098e-4 * t + 5.0231e-6 * t**2


def davies(I):
    """Davies function D(I) = sqrt(I)/(1 + sqrt(I)) - 0.3 I."""
    s = np.sqrt(I)
    return s / (1 + s) - 0.3 * I


def charge_term(z):
    """Change in squared charge for HA(z) -> A(z-1), the mixed-constant Davies term.

    pKa' = pKa0 - A * charge_term(z) * D(I). H+ does not appear because pH is
    defined through its activity.
    """
    return (z - 1) ** 2 - z**2


def enthalpy_term(T, T0):
    """Coefficient of dH in pKa(T): (1/T - 1/T0) / (R ln 10)."""
    return (1 / T - 1 / T0) / (R * LN10)


def heat_capacity_term(T, T0):
    """Coefficient of dCp in pKa(T): (1 - T0/T - ln(T/T0)) / (R ln 10)."""
    return (1 - T0 / T - np.log(T / T0)) / (R * LN10)


def apparent_pka(pka0, dH, dCp, b, z, T, I, T0):
    """Apparent pKa at temperature T and ionic strength I.

    pKa' = pKa0 + dH h(T) + dCp c(T) - A(T) charge_term(z) D(I) + b I,
    where pKa0 is the value at T0 and I = 0.
    """
    return (pka0
            + dH * enthalpy_term(T, T0)
            + dCp * heat_capacity_term(T, T0)
            - debye_huckel_A(T) * charge_term(z) * davies(I)
            + b * I)


def limiting_shift(delta0, aT, aI, T, I, T0):
    """Chemical shift of one ionisation state: delta0 + aT (T - T0) + aI I."""
    return delta0 + aT * (T - T0) + aI * I


# ---------------------------------------------------------------------------
# Populations and observed shifts in fast exchange
# ---------------------------------------------------------------------------

def populations(pH, pkas):
    """Fractional populations of the ionisation states.

    pH:   array of n sample pH values.
    pkas: n x m array of pKa values, ascending along each row.
    Returns an n x (m + 1) array; each row sums to one.

    The state with j protons removed has log weight
    ln10 * sum_{k <= j} (pH - pKa_k).
    """
    steps = LN10 * (pH[:, None] - pkas)
    logw = np.concatenate([np.zeros((len(pH), 1)), np.cumsum(steps, axis=1)], axis=1)
    logw -= logw.max(axis=1, keepdims=True)
    w = np.exp(logw)
    return w / w.sum(axis=1, keepdims=True)


def observed_shift(pH, pkas, deltas):
    """Population-weighted average shift (fast exchange).

    pH: n values; pkas: n x m; deltas: n x (m + 1) limiting shifts.
    """
    return np.sum(populations(pH, pkas) * deltas, axis=1)


def shift_slope(pH, pkas, deltas):
    """d(observed shift)/d(pH), in ppm per pH unit.

    The population of state j changes as df_j/dpH = ln10 f_j (j - nbar), where
    nbar = sum_j j f_j is the mean number of protons removed.
    """
    f = populations(pH, pkas)
    j = np.arange(f.shape[1])
    nbar = f @ j
    return LN10 * np.sum(f * (j[None, :] - nbar[:, None]) * deltas, axis=1)
