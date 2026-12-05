"""Repair loop, equation (1), and the sentinel.

Section IV tests four facts in order: the node-local clone matches the
digest, a helper on this node propagates it, the upper directory is on the
instance volume, and the workspace link targets the merge. Developer bytes
stay on the upper layer. The clone identifier includes the node name.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from . import paper


def clone_id(digest: str, node: str) -> str:
    return f"{digest}@{node}"


@dataclass
class Checkout:
    digest: str
    instance: str
    link_name: str
    node: str | None
    intent: bool = True
    clone_node: str | None = None
    clone_digest: str | None = None
    helper_node: str | None = None
    upper_on_instance: bool = True
    link_targets_merge: bool = True
    edits_on_upper: bool = True
    alert: str | None = None

    def clone_identity(self) -> str | None:
        if self.clone_node is None or self.clone_digest is None:
            return None
        return clone_id(self.clone_digest, self.clone_node)

    def healthy(self) -> bool:
        if not self.intent or self.node is None:
            return False
        clone_ok = self.clone_node == self.node and self.clone_digest == self.digest
        helper_ok = self.helper_node == self.node
        return clone_ok and helper_ok and self.upper_on_instance and self.link_targets_merge

    def repair(self, destination_known: bool = True) -> None:
        """One pass. The first miss is repaired before later checks run."""
        if not self.intent:
            return
        if not destination_known or self.node is None:
            return
        if self.helper_node is not None and self.helper_node != self.node:
            self.helper_node = None
        if self.clone_node != self.node or self.clone_digest != self.digest:
            self.clone_node = self.node
            self.clone_digest = self.digest
        if self.helper_node != self.node:
            self.helper_node = self.node
        self.upper_on_instance = True
        self.link_targets_merge = True

    def delete_instance(self) -> None:
        self.intent = False
        self.clone_node = None
        self.clone_digest = None
        self.helper_node = None
        self.link_targets_merge = False
        self.node = None


def fresh_checkout(node: str = "node-a") -> Checkout:
    checkout = Checkout(
        digest="rev-1",
        instance="instance-1",
        link_name="workspace",
        node=node,
        clone_node=node,
        clone_digest="rev-1",
        helper_node=node,
    )
    return checkout


def sandbox_state(checkout: Checkout) -> str:
    if not checkout.intent:
        return "Removed"
    if checkout.healthy() and checkout.edits_on_upper:
        return "Present"
    return "Absent"


def apply_event(checkout: Checkout, event: str, new_node: str | None = None) -> str:
    if event == "helper_exits":
        checkout.helper_node = None
        checkout.repair()
    elif event == "instance_restarts":
        checkout.helper_node = None
        checkout.link_targets_merge = False
        checkout.repair()
    elif event == "stop_then_start":
        checkout.helper_node = None
        checkout.link_targets_merge = False
        if not checkout.intent:
            raise RuntimeError("stop must keep the intent")
        checkout.repair()
    elif event == "node_drained":
        if new_node is None:
            raise ValueError("drain requires the node that receives the pod")
        checkout.node = new_node
        checkout.helper_node = None
        checkout.link_targets_merge = False
        checkout.repair()
    elif event == "node_lost":
        if new_node is None:
            raise ValueError("node loss requires the replacement node")
        checkout.node = new_node
        checkout.helper_node = None
        checkout.link_targets_merge = False
        checkout.repair()
    elif event == "instance_deleted":
        checkout.delete_instance()
    else:
        raise ValueError(f"unknown event {event}")
    return sandbox_state(checkout)


@dataclass
class SessionWindow:
    pairs: list[tuple[str, str]] = field(default_factory=list)
    prepared: str | None = None
    intent_digests: set[str] = field(default_factory=set)

    def observe(self, previous: str, current: str) -> None:
        self.pairs.append((previous, current))
        self.intent_digests.add(current)

    def count_previous(self, previous: str) -> int:
        return sum(1 for left, _ in self.pairs if left == previous)

    def count_pair(self, previous: str, current: str) -> int:
        return sum(1 for left, right in self.pairs if left == previous and right == current)

    def probability(self, previous: str, current: str) -> float | None:
        """Equation (1): P(d | d_prev) = C(d_prev, d) / C(d_prev)."""
        total = self.count_previous(previous)
        if total == 0:
            return None
        return self.count_pair(previous, current) / total

    def consider_prepare(self, previous: str, predicted: str, node_has_digest: bool) -> bool:
        """Prepare a read-only clone only. Do not create an intent or a link."""
        if node_has_digest or self.prepared is not None:
            return False
        if self.count_previous(previous) < paper.PREVIOUS_OBSERVATIONS_MIN:
            return False
        probability = self.probability(previous, predicted)
        if probability is None or probability < paper.RATIO_MIN:
            return False
        self.prepared = predicted
        return True

    def end_session(self) -> None:
        if self.prepared is not None and self.prepared not in self.intent_digests:
            self.prepared = None


def sentinel(write_succeeded_on_lower: bool, bind_left_peer_group: bool, checkout: Checkout) -> bool:
    """A successful lower-layer write, or a bind that leaves the peer group.

    A write that fails on the lower layer is the required outcome.
    A violation removes the helper, keeps the intent, and raises an alert.
    """
    if not write_succeeded_on_lower and not bind_left_peer_group:
        return False
    checkout.helper_node = None
    checkout.alert = "boundary"
    return True
