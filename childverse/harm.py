"""Page 3: what happens, who does it, and why children stay trapped.

All data are from one UNICEF report, 21 countries, ages 12 to 17.
Formulas 6 to 9 in docs/METHODS.md.
"""
import numpy as np

from .files import column, rows, totals


def what_happens():
    t = totals()
    base = t["children_affected"]
    return {"unwanted_content": 100 * t["unwanted_content"] / base,
            "on_social_media": t["on_social_media"],
            "asked_for_sexual_talk_or_images": 100 * t["asked_for_sexual_talk_or_images"] / base,
            "images_shared": 100 * t["images_shared"] / base,
            "in_online_games": t["in_online_games"]}


def who():
    t = totals()
    return {k: t[k] for k in ("someone_known", "not_identified", "stranger")}


def factors():
    """Each reason inside each country, on a base of 100 cases."""
    c = rows("countries.csv")
    col = lambda k: np.array(column(c, k))
    silent = col("told_no_one")
    part = lambda k: silent * col(k) / 100
    return {"knew_the_offender": col("offender_known"),
            "told_no_one": silent,
            "first_met_online": col("first_met_online"),
            "offered_money_or_gifts": 100 * col("offered_money_children") / col("affected_children"),
            "stranger": col("offender_stranger"),
            "did_not_know_whom_to_tell": part("silent_did_not_know_whom"),
            "shame": part("silent_shame"),
            "thought_it_was_not_serious": part("silent_not_serious"),
            "fear_of_trouble": part("silent_fear_of_trouble")}


def reasons(draws=10_000, seed=42):
    """Mean of the countries, with a 95% range from drawing countries again and again."""
    out = {}
    for name, v in factors().items():
        v = v[~np.isnan(v)]
        pick = np.random.default_rng(seed).integers(0, len(v), (draws, len(v)))
        low, high = np.percentile(v[pick].mean(1), [2.5, 97.5])
        out[name] = {"mean": float(v.mean()), "low": float(low), "high": float(high), "countries": len(v)}
    return out


def one_in_five():
    """Two ways to count: every country equal, or every child equal."""
    c = rows("countries.csv")
    rate, affected = np.array(column(c, "affected_percent")), np.array(column(c, "affected_children"))
    online = affected / rate * 100
    return {"mean_of_countries": float(rate.mean()), "all_children_together": float(100 * affected.sum() / online.sum()),
            "children_affected": int(affected.sum()), "children_affected_million": float(affected.sum() / 1e6)}


def reports_growth():
    """Page 2: how many times more online enticement reports in 2025 than in 2021 (US, NCMEC)."""
    t = totals()
    return t["reports_2025"] / t["reports_2021"]
