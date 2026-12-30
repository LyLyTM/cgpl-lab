import unittest
from fractions import Fraction

from cgpl_lab import (
    DEXJOCO_GAIN, DEXJOCO_PCT, EMBODIED_GAIN, EMBODIED_PCT,
    failure_cut, failure_pct, headroom_left, implied_baseline,
    param_range_ratio, success_ratio, worst_task_floor,
)


class TestCgplLab(unittest.TestCase):
    def test_dexjoco_baseline(self):
        self.assertEqual(implied_baseline(DEXJOCO_PCT, DEXJOCO_GAIN), Fraction(376, 5))  # 75.2

    def test_embodied_baseline(self):
        self.assertEqual(implied_baseline(EMBODIED_PCT, EMBODIED_GAIN), Fraction(663, 10))  # 66.3

    def test_dexjoco_failure_cut(self):
        # 23.2 of the baseline's 24.8 failure points removed
        self.assertEqual(failure_cut(DEXJOCO_PCT, DEXJOCO_GAIN), Fraction(145, 155))

    def test_embodied_failure_cut(self):
        # 28.1 of 33.7 failure points removed
        self.assertEqual(failure_cut(EMBODIED_PCT, EMBODIED_GAIN), Fraction(281, 337))

    def test_failure_rates(self):
        self.assertEqual(failure_pct(DEXJOCO_PCT), Fraction(8, 5))    # 1.6
        self.assertEqual(failure_pct(EMBODIED_PCT), Fraction(28, 5))  # 5.6

    def test_success_ratios(self):
        self.assertEqual(success_ratio(DEXJOCO_PCT, DEXJOCO_GAIN), Fraction(123, 94))
        self.assertEqual(success_ratio(EMBODIED_PCT, EMBODIED_GAIN), Fraction(944, 663))

    def test_param_ratio(self):
        self.assertEqual(param_range_ratio(), Fraction(45, 31))

    def test_headroom(self):
        self.assertEqual(headroom_left(DEXJOCO_PCT), Fraction(8, 5))
        self.assertEqual(headroom_left(EMBODIED_PCT), Fraction(28, 5))

    def test_worst_task_floor_dexjoco(self):
        self.assertEqual(worst_task_floor(DEXJOCO_PCT, 10), Fraction(84))
        self.assertEqual(worst_task_floor(DEXJOCO_PCT, 20), Fraction(68))

    def test_worst_task_floor_embodied(self):
        self.assertEqual(worst_task_floor(EMBODIED_PCT, 10), Fraction(44))
        self.assertEqual(worst_task_floor(EMBODIED_PCT, 20), Fraction(0))

    def test_gain_gap(self):
        self.assertEqual(EMBODIED_GAIN - DEXJOCO_GAIN, Fraction(49, 10))  # 4.9 points


if __name__ == "__main__":
    unittest.main()
