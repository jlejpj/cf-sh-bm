"""Table I, equation (1), and the sentinel, executed rather than copied."""

import unittest

from bindmount.fabric import SessionWindow, fresh_checkout, sentinel
from bindmount.verify import check_node_rules, check_score, check_sentinel, check_table_i


class RepairTest(unittest.TestCase):
    def test_every_table_i_row_matches_the_manuscript(self):
        for row in check_table_i():
            self.assertTrue(row["matches"], row)
            self.assertEqual(row["executed"], row["paper"])

    def test_edits_stay_on_the_upper_layer_after_node_loss(self):
        from bindmount.fabric import apply_event

        checkout = fresh_checkout()
        apply_event(checkout, "node_lost", "node-c")
        self.assertTrue(checkout.edits_on_upper)
        self.assertEqual(checkout.clone_node, "node-c")
        self.assertNotEqual(checkout.helper_node, "node-a")

    def test_stop_keeps_the_intent_until_start(self):
        checkout = fresh_checkout()
        checkout.helper_node = None
        checkout.link_targets_merge = False
        self.assertTrue(checkout.intent)
        self.assertFalse(checkout.healthy())
        checkout.repair()
        self.assertTrue(checkout.healthy())

    def test_scheduler_must_bind_a_node_before_a_clone_is_placed(self):
        rules = check_node_rules()
        self.assertTrue(rules["waits_for_scheduler"])
        self.assertTrue(rules["distinct_node_ids"])
        self.assertTrue(rules["clone_on_new_node"])

    def test_score_follows_equation_1(self):
        window = SessionWindow()
        for _ in range(4):
            window.observe("rev-1", "rev-2")
        self.assertEqual(window.probability("rev-1", "rev-2"), 1.0)
        score = check_score()
        self.assertTrue(score["below_four"])
        self.assertTrue(score["prepares_at_one_half"])
        self.assertTrue(score["prepare_does_not_create_intent"])
        self.assertTrue(score["below_one_half"])
        self.assertTrue(score["skips_when_present"])
        self.assertTrue(score["at_most_one_prepared_clone"])
        self.assertTrue(score["deletes_unused"])
        self.assertTrue(score["sessions_are_separate"])

    def test_sentinel_keeps_the_intent(self):
        boundary = check_sentinel()
        self.assertTrue(boundary["rejection_is_allowed"])
        self.assertTrue(boundary["write_removes_helper"])
        self.assertTrue(boundary["bind_removes_helper"])
        self.assertTrue(boundary["repair_rebuilds"])
        quiet = fresh_checkout()
        self.assertFalse(sentinel(False, False, quiet))


if __name__ == "__main__":
    unittest.main()
