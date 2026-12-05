"""Summary figures must recompute cleanly."""

import unittest

from bindmount.verify import all_checks, check_capacity


class PaperArithmeticTest(unittest.TestCase):
    def test_helper_count_is_7_times_15(self):
        capacity = check_capacity()
        self.assertEqual(capacity["helpers"], 105)
        self.assertTrue(capacity["helpers_match_paper"])

    def test_private_copies_are_100_times_2_5_tb(self):
        capacity = check_capacity()
        self.assertEqual(capacity["private_tb"], 250.0)
        self.assertTrue(capacity["private_tb_match_paper"])

    def test_stated_checkout_bounds_are_in_the_ratio_10(self):
        capacity = check_capacity()
        self.assertEqual(capacity["time_ratio"], 10.0)
        self.assertTrue(capacity["warm_is_faster_than_cold_bound"])

    def test_full_node_fits_the_pod_limit(self):
        capacity = check_capacity()
        self.assertLess(capacity["helpers"], 200)
        self.assertAlmostEqual(capacity["helper_cpu_total"], 5.25)

    def test_all_published_checks(self):
        self.assertTrue(all_checks()["passed"])


if __name__ == "__main__":
    unittest.main()
