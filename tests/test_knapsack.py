"""Tests for knapsack.py. Run from the repo root:

    python -m unittest discover -s tests -v
"""

import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import knapsack
from knapsack import CLASSIC_CAPACITY, CLASSIC_ITEMS, run_bb, run_dp, run_greedy


class TestClassicInstance(unittest.TestCase):
    # (60,10) (100,20) (120,30), capacity 50: optimum 220, greedy 160.
    def test_dp_optimum(self):
        value, _ = run_dp(CLASSIC_ITEMS, CLASSIC_CAPACITY)
        self.assertEqual(value, 220)

    def test_bb_optimum(self):
        value, _ = run_bb(CLASSIC_ITEMS, CLASSIC_CAPACITY)
        self.assertEqual(value, 220)

    def test_greedy_suboptimal(self):
        value, _ = run_greedy(CLASSIC_ITEMS, CLASSIC_CAPACITY)
        self.assertEqual(value, 160)


class TestAgreementOnRandomInstances(unittest.TestCase):
    def test_dp_and_bb_agree_greedy_never_beats_them(self):
        rng = random.Random(99)
        for _ in range(60):
            n = rng.randint(0, 16)
            items = [(rng.randint(0, 200), rng.randint(1, 80)) for _ in range(n)]
            capacity = rng.randint(0, 300)
            dp_value, _ = run_dp(items, capacity)
            bb_value, _ = run_bb(items, capacity)
            greedy_value, _ = run_greedy(items, capacity)
            self.assertEqual(dp_value, bb_value)
            self.assertLessEqual(greedy_value, dp_value)


class TestEdgeCases(unittest.TestCase):
    def test_empty_and_zero_capacity(self):
        for run in (run_greedy, run_dp, run_bb):
            self.assertEqual(run([], 10)[0], 0)
            self.assertEqual(run([(10, 5)], 0)[0], 0)
            self.assertEqual(run([(10, 100)], 50)[0], 0)  # item too heavy

    def test_everything_fits(self):
        items = [(10, 1), (20, 2), (30, 3)]
        for run in (run_greedy, run_dp, run_bb):
            self.assertEqual(run(items, 100)[0], 60)


class TestValidation(unittest.TestCase):
    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            run_dp([(10, 0)], 10)  # zero weight
        with self.assertRaises(ValueError):
            run_bb([(-5, 3)], 10)  # negative value
        with self.assertRaises(ValueError):
            run_greedy([(10, 5)], -1)  # negative capacity
        with self.assertRaises(TypeError):
            run_dp([(10.5, 5)], 10)  # non-integer value
        with self.assertRaises(TypeError):
            run_dp([(10, 5)], 10.5)  # non-integer capacity


class TestImportHasNoSideEffects(unittest.TestCase):
    def test_module_exposes_api(self):
        for name in ("run_greedy", "run_dp", "run_bb", "main"):
            self.assertTrue(callable(getattr(knapsack, name)))


if __name__ == "__main__":
    unittest.main()
