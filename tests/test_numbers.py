"""Run:  python -m unittest

1. Each formula is checked against an answer worked out by hand.
2. Each calculated number printed in the entry is checked against the code.
3. Each claim must point to a source that exists.
"""
import math
import unittest

import numpy as np

import run
from childverse import apps, distress, needs, safety
from childverse.files import rows

RESULT = run.calculate()


def find(path):
    """Look up a dotted path. Area names contain spaces and commas but no dots."""
    v = RESULT
    for key in path.split("."):
        v = v[key]
    return v


class Formulas(unittest.TestCase):
    def test_logit_and_back(self):
        self.assertAlmostEqual(needs.logit(0.5), 0)
        self.assertAlmostEqual(needs.expit(needs.logit(0.167)), 0.167)

    def test_linked_share(self):
        # 20% exposed, risk doubled: 0.2 x 1 / (1 + 0.2 x 1) = 1/6
        self.assertAlmostEqual(distress.linked_share(0.2, 2), 1 / 6)

    def test_average_of_equal_studies(self):
        # three studies that agree: the average is the same number and I squared is 0
        (mean, low, high), i2 = distress.average_ratio(np.array([2.0, 2, 2]), np.array([.1, .1, .1]))
        self.assertAlmostEqual(mean, 2)
        self.assertAlmostEqual(high, 2 * math.exp(1.96 * .1 / math.sqrt(3)))
        self.assertEqual(i2, 0)

    def test_cube_root_mean(self):
        # app A has 50, 50, 50 and app B has 50, 50, 50: both must get 50
        same = {"A": 1, "B": 1}
        self.assertEqual({k: round(v, 9) for k, v in apps.cube_root_mean([same] * 3).items()}, {"A": 50, "B": 50})
        # 80/20, 50/50, 50/50: A gets 2 / (2 + cube root of 2 x cube root of 4 / 2 ...) worked out directly
        got = apps.cube_root_mean([{"A": 8, "B": 2}, same, same])["A"]
        a, b = (80 * 50 * 50) ** (1 / 3), (20 * 50 * 50) ** (1 / 3)
        self.assertAlmostEqual(got, 100 * a / (a + b))

    def test_rounding_keeps_100(self):
        self.assertEqual(sum(apps.whole({"a": 33.4, "b": 33.3, "c": 33.3}).values()), 100)

    def test_snapchat_by_hand(self):
        self.assertAlmostEqual(RESULT["apps"]["crimes_per_million"]["Snapchat"], 3648 / 7.1147673, places=3)

    def test_group_counts(self):
        self.assertEqual(math.comb(14, 1) + math.comb(14, 2) + math.comb(14, 3), RESULT["failures"]["tested_1_to_3"])
        self.assertEqual(5 * 5 * 5 * 6 * 3, RESULT["rules"]["approaches"])

    def test_no_teams_means_no_help(self):
        self.assertFalse(safety.help_arrives({"Team 1", "Team 2", "Team 3", "Team 4"}))


class Entry(unittest.TestCase):
    def test_printed_numbers(self):
        for c in rows("claims.csv"):
            if c["check"]:
                with self.subTest(c["id"], claim=c["claim"]):
                    self.assertEqual(round(find(c["check"]), int(c["digits"])), float(c["value"]))

    def test_shares_add_up(self):
        self.assertAlmostEqual(sum(RESULT["needs"]["share"].values()), 100)
        self.assertEqual(sum(RESULT["apps"]["joined"].values()), 100)
        self.assertEqual(sum(RESULT["who"].values()), 100)

    def test_same_answer_with_more_draws(self):
        # the reason 10,000 draws are enough: 50,000 give the same printed range
        a, b = RESULT["needs"], needs.shares(50_000)
        for k in ("digital", "digital_low", "digital_high"):
            self.assertEqual(round(a[k]), round(b[k]))


class Proof(unittest.TestCase):
    def test_every_source_exists(self):
        known = {s["id"] for s in rows("sources.csv")}
        used = {i for c in rows("claims.csv") for i in c["sources"].split()}
        used |= {r["source"] for r in rows("needs.csv")} | {r["source"] for r in rows("totals.csv")}
        self.assertEqual(used - known, set())

    def test_every_source_is_unique(self):
        ids = [s["id"] for s in rows("sources.csv")]
        self.assertEqual(len(ids), len(set(ids)))

    def test_every_sourced_claim_names_a_source(self):
        for c in rows("claims.csv"):
            if c["kind"] == "source":
                self.assertTrue(c["sources"], c["claim"])


if __name__ == "__main__":
    unittest.main()
