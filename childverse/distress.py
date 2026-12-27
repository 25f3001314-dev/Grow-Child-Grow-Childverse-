"""Extra, not used in the final entry: how much serious distress is linked to online abuse?

A link, not a cause. Formulas 15 and 16 in docs/METHODS.md.
"""
import numpy as np

from .files import column, rows


def linked_share(p, rr):
    """Levin's formula."""
    return p * (rr - 1) / (1 + p * (rr - 1))


def average_ratio(rr, se):
    """DerSimonian and Laird, random effects. Returns the average, its 95% range and I squared."""
    y, w = np.log(rr), 1 / se ** 2
    q = (w * (y - (w * y).sum() / w.sum()) ** 2).sum()
    df = len(y) - 1
    tau2 = max(0, (q - df) / (w.sum() - (w ** 2).sum() / w.sum()))
    w = 1 / (se ** 2 + tau2)
    m, s = (w * y).sum() / w.sum(), w.sum() ** -0.5
    return [float(v) for v in np.exp([m, m - 1.96 * s, m + 1.96 * s])], float(max(0, 1 - df / q)) if q else 0.0


def link():
    c = rows("countries.csv")
    p = np.array(column(c, "affected_percent")) / 100
    out = {}
    for name in ("suicidal", "selfharm"):
        rr, low, high = (np.array(column(c, f"{name}_{k}")) for k in ("rr", "low", "high"))
        (mean, lo, hi), i2 = average_ratio(rr, np.log(high / low) / 3.92)
        out[name] = {"average_ratio": mean, "low": lo, "high": hi, "i_squared": 100 * i2,
                     "median_ratio": float(np.median(rr)),
                     "linked_share": float(100 * np.median(linked_share(p, rr)))}
    return out
