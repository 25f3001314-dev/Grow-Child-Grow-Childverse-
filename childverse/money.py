"""Page 5: what it may cost. These are estimates, not a tested budget."""
from .files import rows

LESSON_USD = 13.50      # one Indian school programme, Kivela 2013
ADS_USD = 11e9          # adverts shown to under-18s, US, 2022
SPARE = 0.15            # kept aside in the pilot for surprises


def budget():
    cost = {r["item"]: float(r["usd_per_child_per_year"]) for r in rows("cost.csv")}
    low = sum(cost.values())
    high = low - cost["Teaching and cards"] + LESSON_USD
    pilot = sum(float(r["count"]) * float(r["unit_cost_usd"]) for r in rows("pilot.csv"))
    cent = ADS_USD * 0.01
    return {"low_per_child": low, "high_per_child": high,
            "one_cent_of_ads_million": cent / 1e6, "times_the_need": cent / (high * 1e6),
            "pilot": pilot * (1 + SPARE), "pilot_thousand": pilot * (1 + SPARE) / 1e3}
