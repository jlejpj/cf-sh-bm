"""Write the paper results calculated by this program."""

from __future__ import annotations

import json
from pathlib import Path

from . import paper
from .verify import all_checks


def _row(cells: list[str]) -> str:
    return "| " + " | ".join(cells) + " |"


def paper_report(checks: dict) -> str:
    capacity = checks["capacity"]
    lines = [
        "# Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes",
        "",
        "Results for Credential-Free Self-Healing Bind Mounts",
        "for Concurrent Monorepo Sandboxes.",
        "This program calculates the helper count, the private-copy total,",
        "and the ratio of the stated checkout bounds, and it executes the",
        "repair loop, equation (1), and the sentinel.",
        "The run stops if a calculated number or a Table I outcome does not",
        "match Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes.",
        "",
        f"Result: **{'PASS' if checks['passed'] else 'FAIL'}**.",
        "",
        "## Table II. Production comparison on a 2.5 TB tree",
        "",
        _row(["Measure", "Private copy", "This fabric"]),
        _row(["---", "---", "---"]),
    ]
    for row in paper.TABLE_II:
        lines.append(_row([row["measure"], row["private_copy"], row["this_fabric"]]))
    lines.extend(
        [
            "",
            "## Calculated from the recorded figures",
            "",
            _row(["Quantity", "Calculated", "Reported"]),
            _row(["---", "---:", "---:"]),
            _row(
                [
                    "Helpers on a full node",
                    str(capacity["helpers"]),
                    str(paper.PAPER_HELPERS),
                ]
            ),
            _row(
                [
                    "Private copies of a 2.5 TB tree, 100 developers (TB)",
                    f"{capacity['private_tb']:g}",
                    f"{paper.PAPER_PRIVATE_TB:g}",
                ]
            ),
            _row(
                [
                    "Ratio of the stated checkout bounds (10 min / 1 min)",
                    f"{capacity['time_ratio']:g}",
                    "about 10 min / under 1 min",
                ]
            ),
            _row(
                [
                    "CPU for the calculated helper count",
                    f"{capacity['helper_cpu_total']:g}",
                    "0.05 CPU each, 105 helpers",
                ]
            ),
            "",
            "The helper count is 7 × 15. The private-copy total is 100 × 2.5 TB.",
            "The time ratio uses the about-10-minute private copy and the",
            "under-1-minute bound in Credential-Free Self-Healing Bind Mounts",
            "for Concurrent Monorepo Sandboxes. The warm path is the",
            "under-5-second bound, which is shorter than the one-minute bound.",
            "The CPU row is 0.05 × 105.",
            "Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo",
            "Sandboxes states the per-helper cost and the helper count.",
            "",
            "## Table I. Events the repair loop absorbs",
            "",
            "Each row is the sandbox state after the repair loop runs.",
            "",
            _row(["Event", "Executed", "Reported"]),
            _row(["---", "---", "---"]),
        ]
    )
    for row in checks["table_i"]:
        lines.append(_row([row["event"], row["executed"], row["paper"]]))
    lines.extend(
        [
            "",
            "## Equation (1)",
            "",
            "P(d | d_prev) = C(d_prev, d) / C(d_prev).",
            "A clone is prepared only when that ratio is at least one half,",
            "the preceding digest has been seen at least four times, and the",
            "node does not already hold the digest. Preparing a clone does not",
            "create an intent. At most one prepared clone is kept per session.",
            "An unused prepare is deleted when the session ends.",
            "",
            "## Sentinel",
            "",
            "A write that fails on the lower layer is not a violation.",
            "A write that succeeds there, or a bind that leaves the peer group,",
            "removes the helper, keeps the intent, and raises an alert.",
            "The next repair pass rebuilds the propagation from the digest.",
            "",
            "## What this run is",
            "",
            "The checkout times, the helper cost of about 0.05 CPU, and the",
            "failure outcomes are the production figures in Credential-Free",
            "Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes.",
            "This program calculates the helper count, the 250 TB private-copy",
            "total, and the ratio of the stated time bounds, and it executes",
            "the control rules. It does not copy a 2.5 TB tree and does not",
            "re-time the production cluster.",
            "",
        ]
    )
    return "\n".join(lines)


def write_paper_results(results_dir: Path) -> dict:
    checks = all_checks()
    if not checks["passed"]:
        raise SystemExit(
            "Calculated results do not match Credential-Free Self-Healing Bind Mounts "
            "for Concurrent Monorepo Sandboxes."
        )
    results_dir.mkdir(parents=True, exist_ok=True)
    (results_dir / "report.md").write_text(paper_report(checks), encoding="utf-8")
    payload = {
        "passed": True,
        "paper": "Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes",
        "capacity": checks["capacity"],
        "table_i": checks["table_i"],
        "table_ii": list(paper.TABLE_II),
        "nodes": checks["nodes"],
        "score": checks["score"],
        "sentinel": checks["sentinel"],
        "independent_intents": checks["independent_intents"],
    }
    (results_dir / "metrics.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return checks
