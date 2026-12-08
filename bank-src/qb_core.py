"""Question-bank core: builders shared by every unit file.

Each builder appends a dict to BANK. Correct MC choice is stored first; the site shuffles.
Numeric answers are passed as computed Python values, never typed by hand.
"""
import math

BANK = []
_counts = {}

# Atomic masses (g/mol) used across the bank (standard 4-sig-fig table values)
AM = {"H": 1.008, "He": 4.003, "Li": 6.941, "Be": 9.012, "B": 10.81, "C": 12.01, "N": 14.01,
      "O": 16.00, "F": 19.00, "Ne": 20.18, "Na": 22.99, "Mg": 24.31, "Al": 26.98, "Si": 28.09,
      "P": 30.97, "S": 32.07, "Cl": 35.45, "Ar": 39.95, "K": 39.10, "Ca": 40.08, "Fe": 55.85,
      "Cu": 63.55, "Zn": 65.38, "Br": 79.90, "Ag": 107.87, "I": 126.90, "Ba": 137.33, "Pb": 207.2}
NA = 6.022e23
R_J = 8.314       # J/(mol K)
R_L = 0.08206     # L atm/(mol K)
KW = 1.0e-14


def mm(formula):
    """Molar mass from a dict like {'C':6,'H':12,'O':6}."""
    return sum(AM[e] * n for e, n in formula.items())


def _items(items):
    if isinstance(items, str):
        items = [items]
    for it in items:
        assert len(it) == 5 and it[2] == ".", it
    return list(items)


def _new(items, qtype, q, explain, diff, tags):
    items = _items(items)
    lec = items[0][:2]
    _counts[lec] = _counts.get(lec, 0) + 1
    d = {"id": f"L{lec}-{_counts[lec]:03d}", "lec": lec, "items": items, "type": qtype,
         "q": q.strip(), "explain": explain.strip(), "diff": diff}
    if tags:
        d["tags"] = tags
    BANK.append(d)
    return d


def mc(items, q, correct, wrong, explain, diff=1, tags=None):
    assert correct not in wrong, q
    assert len(set(wrong)) == len(wrong), q
    d = _new(items, "mc", q, explain, diff, tags)
    d["choices"] = [correct] + list(wrong)
    d["answer"] = 0
    return d


def tf(items, q, answer, explain, diff=1, tags=None):
    d = _new(items, "tf", q, explain, diff, tags)
    d["answer"] = bool(answer)
    return d


def num(items, q, answer, unit, explain, tol=0.02, diff=2, tags=None, abs_tol=None):
    """Numeric entry. tol is relative tolerance; abs_tol overrides (used for pH, logs)."""
    assert isinstance(answer, (int, float)) and math.isfinite(answer), q
    d = _new(items, "num", q, explain, diff, tags)
    d["answer"] = float(f"{answer:.6g}")
    d["unit"] = unit
    if abs_tol is not None:
        d["abs_tol"] = abs_tol
    else:
        d["tol"] = tol
    return d


def part_mc(q, correct, wrong):
    assert correct not in wrong, q
    return {"type": "mc", "q": q, "choices": [correct] + list(wrong), "answer": 0}


def part_num(q, answer, unit, tol=0.02, abs_tol=None):
    assert math.isfinite(answer), q
    p = {"type": "num", "q": q, "answer": float(f"{answer:.6g}"), "unit": unit}
    if abs_tol is not None:
        p["abs_tol"] = abs_tol
    else:
        p["tol"] = tol
    return p


def frq(items, q, parts, explain, diff=3, tags=None):
    """Multi-part problem. Each part is part_mc / part_num."""
    assert len(parts) >= 2, q
    d = _new(items, "frq", q, explain, diff, tags)
    d["parts"] = parts
    return d


# ---------- formatting helpers ----------
SUP = str.maketrans("0123456789-+", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺")


def sci(x, sf=3):
    """Format in scientific notation with unicode superscripts: 1.23 × 10⁻⁴."""
    if x == 0:
        return "0"
    e = math.floor(math.log10(abs(x)))
    m = x / 10 ** e
    m = round(m, sf - 1)
    if abs(m) >= 10:
        m /= 10
        e += 1
    if -2 <= e <= 3:
        return f"{x:.{max(sf - 1 - e, 0)}f}"
    return f"{m:.{sf - 1}f} × 10{str(e).translate(SUP)}"


def f(x, sf=3):
    """Significant-figure formatting (plain or scientific as appropriate)."""
    return sci(x, sf)


def dp(x, n=2):
    return f"{x:.{n}f}"
