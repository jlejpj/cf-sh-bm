"""Recorded outcomes from Credential-Free Self-Healing Bind Mounts
for Concurrent Monorepo Sandboxes.

Table II cells and the Section VI counts are the production figures in
Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes.
``verify.py`` recalculates the helper count, the private-copy total, and the
ratio of the stated checkout bounds, then checks those results. The repair
loop is executed separately and compared with Table I.
"""

from __future__ import annotations

TREE_TB = 2.5
PRIVATE_COPY_MINUTES = 10.0
FIRST_SANDBOX_LIMIT_MINUTES = 1.0
WARM_SANDBOX_LIMIT_SECONDS = 5.0
SANDBOXES_BEFORE = 1
SANDBOXES_AFTER = 15
HELPER_CPU = 0.05
INSTANCES_ON_FULL_NODE = 7
POD_LIMIT = 200
DEVELOPERS_IN_STORAGE_EXAMPLE = 100

# Numbers printed in Credential-Free Self-Healing Bind Mounts for Concurrent
# Monorepo Sandboxes, recomputed from the inputs above.
PAPER_HELPERS = 105
PAPER_PRIVATE_TB = 250.0

# Equation (1) operating point in Section V. Fixed policy, not a fitted score.
RATIO_MIN = 0.5
PREVIOUS_OBSERVATIONS_MIN = 4

# Table I. The result column is what Credential-Free Self-Healing Bind Mounts
# for Concurrent Monorepo Sandboxes reports after repair.
TABLE_I = (
    {"event": "helper_exits", "label": "Helper exits", "new_node": None, "sandbox": "Present"},
    {"event": "instance_restarts", "label": "Instance restarts", "new_node": None, "sandbox": "Present"},
    {"event": "stop_then_start", "label": "Stop, then start", "new_node": None, "sandbox": "Present"},
    {"event": "node_drained", "label": "Node drained", "new_node": "node-b", "sandbox": "Present"},
    {"event": "node_lost", "label": "Node lost", "new_node": "node-c", "sandbox": "Present"},
    {"event": "instance_deleted", "label": "Instance deleted", "new_node": None, "sandbox": "Removed"},
)

# Table II wording. Numeric limits are the stated bounds, not a tighter sample mean.
TABLE_II = (
    {
        "measure": "First sandbox",
        "private_copy": "about 10 min",
        "this_fabric": "under 1 min",
    },
    {
        "measure": "Next sandbox, clone local",
        "private_copy": "one checkout only",
        "this_fabric": "under 5 s",
    },
    {
        "measure": "Sandboxes per instance",
        "private_copy": "1",
        "this_fabric": "15",
    },
    {
        "measure": "After a Table I event",
        "private_copy": "check out again",
        "this_fabric": "no developer step",
    },
    {
        "measure": "Edits if the clone is new",
        "private_copy": "on the private copy",
        "this_fabric": "kept on upper layer",
    },
    {
        "measure": "Helper CPU",
        "private_copy": "none",
        "this_fabric": "about 0.05 each",
    },
)
