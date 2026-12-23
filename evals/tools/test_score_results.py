import os
import unittest

from score_results import load, margin_of_error, score

HERE = os.path.dirname(os.path.abspath(__file__))


class ScoreResultsTest(unittest.TestCase):
    def setUp(self):
        self.result = score(load(os.path.join(HERE, "sample-results.csv")))

    def test_overall_matches_run_1_in_the_docs(self):
        self.assertEqual((self.result["passed"], self.result["total"]), (17, 20))
        self.assertAlmostEqual(self.result["rate"], 0.85)

    def test_slices_below_bar_are_named(self):
        self.assertEqual(self.result["failing_slices"], ["ambiguous", "edge"])
        self.assertEqual(self.result["failed_cases"], ["A02", "E02", "E03"])
        self.assertEqual(self.result["decision"], "fix")

    def test_all_passing_run_ships(self):
        rows = [{"case_id": "T01", "slice": "typical", "passed": True}]
        self.assertEqual(score(rows)["decision"], "ship")

    def test_edge_slice_tolerates_one_failure_in_five(self):
        rows = [{"case_id": "E0" + str(i), "slice": "edge", "passed": i != 1} for i in range(1, 6)]
        self.assertEqual(score(rows)["decision"], "ship")

    def test_margin_of_error_matches_eval_set_design(self):
        self.assertAlmostEqual(margin_of_error(0.9, 100), 0.059, places=3)
        self.assertAlmostEqual(margin_of_error(0.9, 300), 0.034, places=3)


if __name__ == "__main__":
    unittest.main()
