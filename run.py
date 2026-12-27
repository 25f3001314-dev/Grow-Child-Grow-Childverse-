"""Make every number and chart again.

    python run.py            only works if something changed since the last run
    python run.py --force    work again anyway
    python run.py --carbon   also estimate the carbon of one run (needs: pip install codecarbon)
"""
import hashlib
import json
import sys

from childverse import apps, charts, distress, harm, money, needs, safety
from childverse.files import HOME

OUT = HOME / "results"


def calculate(draws=10_000):
    return {"needs": needs.shares(draws), "what_happens": harm.what_happens(), "who": harm.who(),
            "reasons": harm.reasons(draws), "one_in_five": harm.one_in_five(), "apps": apps.scores(),
            "distress": distress.link(), "reports_growth": harm.reports_growth(), "failures": safety.failures(), "rules": safety.rules(), "money": money.budget()}


def fingerprint():
    """Changes when any data file or any line of code changes."""
    h = hashlib.sha256()
    for f in sorted([*(HOME / "data").glob("*.csv"), *(HOME / "childverse").glob("*.py")]):
        h.update(f.name.encode() + f.read_bytes())
    return h.hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, default=float) + "\n", encoding="utf-8")


def main(args):
    OUT.mkdir(exist_ok=True)
    mark, stamp = fingerprint(), OUT / ".fingerprint"
    if "--force" not in args and stamp.exists() and stamp.read_text() == mark:
        print("Nothing changed, so nothing was calculated again. Results are in results/.")
    else:
        r = calculate()
        save("results.json", r)
        for name, svg in charts.everything(r).items():
            (OUT / name).write_text(svg, encoding="utf-8")
        stamp.write_text(mark)
        n, a = r["needs"], r["apps"]
        print(f"Digital safety: {n['digital']:.1f} in 100, range {n['digital_low']:.0f} to {n['digital_high']:.0f} ({n['indicators']} indicators)")
        print(f"Children affected in a year: {r['one_in_five']['children_affected']:,}")
        print("Joined score by app:", ", ".join(f"{k} {v}" for k, v in a["joined"].items()))
        print(f"Paper test: {r['failures']['tested_1_to_3']} groups of failures, help stops in {r['failures']['stops_1_to_3']}")
        print(f"Cost: ${r['money']['low_per_child']:.2f} to ${r['money']['high_per_child']:.2f} for each child, each year")
        print("Saved in results/")
    if "--carbon" in args:
        from childverse import carbon
        c = {"now_10000_draws": carbon.measure(calculate), "before_50000_draws": carbon.measure(lambda: calculate(50_000))}
        save("carbon.json", c)
        for k, v in c.items():
            print(f"{k}: {v['seconds']*1000:.0f} ms, {v['sci_g_per_run']*1000:.3f} mg CO2e per run")


if __name__ == "__main__":
    main(sys.argv[1:])
