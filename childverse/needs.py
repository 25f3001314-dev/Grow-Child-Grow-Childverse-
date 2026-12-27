"""Page 1, the donut: how big is digital safety among 13 things a child needs?

Each indicator is the percent of children who face a gap.
Formulas 1 to 5 in docs/METHODS.md.
"""
import numpy as np

from .files import rows

DIGITAL = "Digital safety"


def logit(p):
    return np.log(p / (1 - p))


def expit(x):
    return 1 / (1 + np.exp(-x))


def gaps():
    """{area: array of gaps between 0 and 1}"""
    out = {}
    for r in rows("needs.csv"):
        out.setdefault(r["area"], []).append(float(r["percent"]) / 100)
    return {a: np.array(v) for a, v in out.items()}


def shares(draws=10_000, seed=42):
    data = gaps()
    areas, p = list(data), list(data.values())
    x = [logit(v) for v in p]
    n = np.array([len(v) for v in p])
    centre = np.array([v.mean() for v in x])

    scores = [np.array([v.mean() for v in p]),
              np.array([np.median(v) for v in p]),
              expit(centre)]
    final = np.mean([s / s.sum() for s in scores], axis=0)

    # Areas with one indicator have no spread of their own, so all areas share one.
    spread = np.sqrt(sum(((v - v.mean()) ** 2).sum() for v in x) / (n - 1).sum())
    rng = np.random.default_rng(seed)
    sim = expit(rng.normal(centre, spread / np.sqrt(n), (draws, len(areas))))
    low, high = np.percentile(sim / sim.sum(1, keepdims=True), [2.5, 97.5], axis=0)

    # Two stress tests: random weights, and leaving out one area at a time.
    d, m = areas.index(DIGITAL), np.mean(scores, axis=0)
    w = rng.dirichlet(np.ones(len(areas)), draws) * m
    weights = np.percentile(w[:, d] / w.sum(1), [2.5, 97.5])
    without = [m[d] / (m.sum() - m[j]) for j in range(len(areas)) if j != d]

    return {"indicators": int(n.sum()), "areas": len(areas),
            "share": {a: float(s * 100) for a, s in zip(areas, final)},
            "digital": float(final[d] * 100),
            "digital_low": float(low[d] * 100), "digital_high": float(high[d] * 100),
            "digital_random_weights": [float(v * 100) for v in weights],
            "digital_leave_one_out": [min(without) * 100, max(without) * 100]}
