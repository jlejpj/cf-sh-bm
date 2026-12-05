"""Recalculate summary figures in Credential-Free Self-Healing Bind Mounts
for Concurrent Monorepo Sandboxes and replay Table I.

The inputs are the recorded tree size, the checkout bounds, the helper cost,
and the node shape. The helper count, the private-copy total, and the ratio
of the stated time bounds are calculated here and compared with
Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes.
"""

from __future__ import annotations

from . import paper
from .fabric import apply_event, clone_id, fresh_checkout, sentinel, SessionWindow


def helper_count() -> int:
    return paper.INSTANCES_ON_FULL_NODE * paper.SANDBOXES_AFTER


def private_copy_tb() -> float:
    return paper.DEVELOPERS_IN_STORAGE_EXAMPLE * paper.TREE_TB


def stated_time_ratio() -> float:
    """About 10 min divided by the under-1-min bound."""
    return paper.PRIVATE_COPY_MINUTES / paper.FIRST_SANDBOX_LIMIT_MINUTES


def helper_cpu_for_full_node() -> float:
    return paper.HELPER_CPU * helper_count()


def check_capacity() -> dict:
    helpers = helper_count()
    storage = private_copy_tb()
    ratio = stated_time_ratio()
    cpu = helper_cpu_for_full_node()
    return {
        "helpers": helpers,
        "helpers_match_paper": helpers == paper.PAPER_HELPERS,
        "private_tb": storage,
        "private_tb_match_paper": storage == paper.PAPER_PRIVATE_TB,
        "time_ratio": ratio,
        "time_ratio_is_10": ratio == 10.0,
        "warm_is_under_five_seconds": paper.WARM_SANDBOX_LIMIT_SECONDS == 5.0,
        "warm_is_faster_than_cold_bound": paper.WARM_SANDBOX_LIMIT_SECONDS < paper.FIRST_SANDBOX_LIMIT_MINUTES * 60,
        "concurrency_rose": paper.SANDBOXES_AFTER == 15 and paper.SANDBOXES_BEFORE == 1,
        "helper_cpu_each": paper.HELPER_CPU,
        "helper_cpu_total": cpu,
        "helpers_inside_pod_limit": helpers < paper.POD_LIMIT and paper.POD_LIMIT == 200,
        "one_clone_tb_per_node": paper.TREE_TB,
    }


def check_table_i() -> list[dict]:
    rows = []
    for spec in paper.TABLE_I:
        checkout = fresh_checkout()
        state = apply_event(checkout, spec["event"], spec["new_node"])
        edits_kept = checkout.edits_on_upper
        if spec["event"] == "instance_deleted":
            ok = (
                state == spec["sandbox"]
                and not checkout.intent
                and checkout.clone_node is None
                and checkout.helper_node is None
            )
        elif spec["event"] == "helper_exits":
            ok = (
                state == spec["sandbox"]
                and checkout.healthy()
                and edits_kept
                and checkout.clone_identity() == clone_id("rev-1", "node-a")
            )
        else:
            ok = state == spec["sandbox"] and checkout.healthy() and edits_kept
        rows.append(
            {
                "event": spec["label"],
                "paper": spec["sandbox"],
                "executed": state,
                "matches": ok,
            }
        )
    return rows


def check_node_rules() -> dict:
    moved = fresh_checkout()
    apply_event(moved, "node_lost", "node-c")
    waiting = fresh_checkout()
    waiting.node = None
    waiting.helper_node = None
    before = waiting.clone_identity()
    waiting.repair(destination_known=False)
    return {
        "clone_on_new_node": moved.clone_identity() == clone_id("rev-1", "node-c"),
        "distinct_node_ids": clone_id("rev-1", "node-a") != clone_id("rev-1", "node-c"),
        "waits_for_scheduler": waiting.clone_identity() == before and waiting.node is None,
    }


def check_score() -> dict:
    short = SessionWindow()
    for _ in range(3):
        short.observe("rev-1", "rev-2")
    below_min = short.consider_prepare("rev-1", "rev-2", node_has_digest=False)

    ready = SessionWindow()
    for _ in range(4):
        ready.observe("rev-1", "rev-2")
    probability = ready.probability("rev-1", "rev-2")
    intents_before = set(ready.intent_digests)
    prepared = ready.consider_prepare("rev-1", "rev-2", node_has_digest=False)

    rare = SessionWindow()
    rare.observe("rev-1", "rev-9")
    for _ in range(3):
        rare.observe("rev-1", "rev-8")
    rare_p = rare.probability("rev-1", "rev-9")

    present = SessionWindow()
    for _ in range(4):
        present.observe("rev-1", "rev-2")
    already = present.consider_prepare("rev-1", "rev-2", node_has_digest=True)

    orphan = SessionWindow()
    for _ in range(4):
        orphan.pairs.append(("rev-1", "rev-2"))
    orphan.consider_prepare("rev-1", "rev-2", node_has_digest=False)
    orphan.end_session()

    # The same hop still meets the one-half rule. A second prepare must be refused.
    second = ready.consider_prepare("rev-1", "rev-2", node_has_digest=False)
    other = SessionWindow()
    return {
        "probability": probability,
        "below_four": not below_min and short.prepared is None,
        "prepares_at_one_half": prepared and probability is not None and probability >= paper.RATIO_MIN,
        "prepare_does_not_create_intent": ready.intent_digests == intents_before and ready.prepared == "rev-2",
        "below_one_half": rare_p == 0.25 and not rare.consider_prepare("rev-1", "rev-9", False),
        "skips_when_present": not already and present.prepared is None,
        "at_most_one_prepared_clone": not second and ready.prepared == "rev-2",
        "deletes_unused": orphan.prepared is None,
        "sessions_are_separate": other.count_previous("rev-1") == 0 and ready.count_previous("rev-1") == 4,
    }


def check_sentinel() -> dict:
    quiet = fresh_checkout()
    benign = sentinel(False, False, quiet)
    poisoned = fresh_checkout()
    violated = sentinel(True, False, poisoned)
    escaped = fresh_checkout()
    left = sentinel(False, True, escaped)
    poisoned.repair()
    return {
        "rejection_is_allowed": not benign and quiet.helper_node == "node-a" and quiet.intent,
        "write_removes_helper": violated and poisoned.intent and poisoned.alert == "boundary",
        "bind_removes_helper": left and escaped.helper_node is None and escaped.intent,
        "repair_rebuilds": poisoned.healthy() and poisoned.edits_on_upper,
    }


def check_independent_intents() -> bool:
    """One missing clone does not block another sandbox on the same instance."""
    first = fresh_checkout()
    second = fresh_checkout()
    second.digest = "rev-2"
    second.clone_digest = "rev-2"
    second.link_name = "workspace-2"
    first.helper_node = None
    second.clone_node = None
    second.clone_digest = None
    first.repair()
    second.repair()
    return first.healthy() and second.healthy() and first.digest == "rev-1" and second.digest == "rev-2"


def all_checks() -> dict:
    capacity = check_capacity()
    table_i = check_table_i()
    nodes = check_node_rules()
    score = check_score()
    boundary = check_sentinel()
    independent = check_independent_intents()
    score_flags = {key: value for key, value in score.items() if key != "probability"}
    passed = (
        capacity["helpers_match_paper"]
        and capacity["private_tb_match_paper"]
        and capacity["time_ratio_is_10"]
        and capacity["warm_is_under_five_seconds"]
        and capacity["warm_is_faster_than_cold_bound"]
        and capacity["concurrency_rose"]
        and capacity["helpers_inside_pod_limit"]
        and all(row["matches"] for row in table_i)
        and all(nodes.values())
        and score["probability"] == 1.0
        and all(score_flags.values())
        and all(boundary.values())
        and independent
    )
    return {
        "passed": passed,
        "capacity": capacity,
        "table_i": table_i,
        "nodes": nodes,
        "score": score,
        "sentinel": boundary,
        "independent_intents": independent,
    }
