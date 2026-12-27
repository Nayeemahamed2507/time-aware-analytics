import unittest

import climate
import cohorts


class ClimateTests(unittest.TestCase):
    def test_uneven_coverage(self):
        self.assertEqual(climate.monthly_means(climate.SAMPLE, 6),
                         (28.5, 29, {2023: 3, 2024: 1}))

    def test_balanced_years(self):
        rows = [("2023-06-01", 27), ("2024-06-01", 29)]
        self.assertEqual(climate.monthly_means(rows, 6)[:2], (28, 28))

    def test_invalid_or_absent(self):
        for rows in ([], climate.SAMPLE * 2, [("2024-06-01", float("nan"))]):
            with self.assertRaises(ValueError):
                climate.monthly_means(rows, 6)


class CohortTests(unittest.TestCase):
    def test_gaps_do_not_cross_campaigns(self):
        naive, matched, gaps = cohorts.compare(reversed(cohorts.SAMPLE))
        self.assertAlmostEqual(naive, 35 / 120)
        self.assertAlmostEqual(matched, 34 / 120)
        self.assertIn(("Social", "2026-06-01"), gaps)
        self.assertEqual(len(gaps), 3)

    def test_year_boundary(self):
        rows = [("A", "2025-12-31", 5, 0), ("A", "2026-01-01", 10, 2)]
        self.assertEqual(cohorts.compare(rows)[:2], (0, 0.4))

    def test_bad_counts_and_missing_pairs(self):
        for rows in (cohorts.SAMPLE * 2, cohorts.SAMPLE[:1],
                     [("A", "2026-06-01", 1, 0), ("A", "2026-06-02", 2, 2)]):
            with self.assertRaises(ValueError):
                cohorts.compare(rows)


if __name__ == "__main__":
    unittest.main()
