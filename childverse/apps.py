"""Page 3: on which app does the risk look highest?

Three ways to measure it, then one joined score.
Formulas 10 to 14 in docs/METHODS.md.
"""
from .files import rows, totals


def table():
    out = {}
    for r in rows("apps.csv"):
        out[r["app"]] = {k: float(v) if v else None for k, v in r.items() if k != "app"}
    return out


def to_100(d):
    s = sum(d.values())
    return {k: 100 * v / s for k, v in d.items()}


def whole(d):
    """Round so that the numbers still add up to 100 (largest remainder method)."""
    w = {k: int(v) for k, v in d.items()}
    for k in sorted(d, key=lambda k: w[k] - d[k])[:100 - sum(w.values())]:
        w[k] += 1
    return w


def young_users():
    """UK users aged 7 to 21, in millions: people of that age x share who use the app.

    Ofcom's child figure is for ages 8 to 17. Age 7 is given the same share.
    """
    pop = {int(r["age"]): int(r["people"]) for r in rows("uk_population.csv")}
    child = sum(n for a, n in pop.items() if a <= 17) / 1e6
    youth = sum(n for a, n in pop.items() if a >= 18) / 1e6
    return {a: child * t["use_8_to_17"] / 100 + youth * t["use_16_to_24"] / 100
            for a, t in table().items() if t["police_crimes"]}


def crimes_per_million(users):
    """Use these only to compare the apps. Only 20 of 43 police forces answered, so the true rates are higher."""
    t = table()
    return {a: t[a]["police_crimes"] / n for a, n in users.items()}


def cube_root_mean(ways):
    """Geometric mean of the ways, app by app, after each way is made to add up to 100."""
    ways = [to_100(w) for w in ways]
    out = {}
    for a in ways[0]:
        product = 1
        for w in ways:
            product *= w[a]
        out[a] = product ** (1 / len(ways))
    return to_100(out)


def scores():
    t, users = table(), young_users()
    apps = list(users)                                   # Telegram drops out here: no police number
    rate = crimes_per_million(users)
    count = {a: t[a]["unicef_of_100_cases"] for a in apps}
    ask = {a: t[a]["thorn_of_100_users"] for a in apps}
    ways = {"count": count, "divide": rate, "ask": ask}
    mean = {a: sum(to_100(w)[a] for w in ways.values()) / 3 for a in apps}
    return {"young_users_million": users,
            "crimes_per_million": rate,
            "divide": whole(to_100(rate)),
            "joined": whole(cube_root_mean(ways.values())),
            "other_apps_crimes": int(totals()["crimes_with_known_app"] - sum(t[a]["police_crimes"] for a in apps)),
            "check_simple_mean": whole(mean),
            "check_without": {k: whole(cube_root_mean([w for n, w in ways.items() if n != k])) for k in ways},
            "check_all_ages": whole(to_100(crimes_per_million({a: t[a]["uk_users_million"] for a in apps}))),
            "check_children_only": whole(to_100({a: t[a]["police_crimes"] / t[a]["use_8_to_17"] for a in apps}))}
