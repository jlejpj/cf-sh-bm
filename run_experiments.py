#!/usr/bin/env python3
"""Reproduce the checked results for Credential-Free Self-Healing Bind Mounts
for Concurrent Monorepo Sandboxes.

From this directory:

    python3 run_experiments.py

That writes results/report.md and results/metrics.json.
The program exits with an error if a calculated number or a Table I outcome
disagrees with Credential-Free Self-Healing Bind Mounts for Concurrent
Monorepo Sandboxes.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from bindmount.report import write_paper_results


def _print_results(checks: dict) -> None:
    capacity = checks["capacity"]
    print("Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes")
    print(f"Paper results: {'PASS' if checks['passed'] else 'FAIL'}")
    print("")
    print("Calculated from the recorded figures")
    print(f"  Helpers              {capacity['helpers']}")
    print(f"  Private copies       {capacity['private_tb']:g} TB")
    print(f"  Checkout-bound ratio {capacity['time_ratio']:g}")
    print(f"  Helper CPU total     {capacity['helper_cpu_total']:g}")
    print("Table I")
    for row in checks["table_i"]:
        print(f"  {row['event']}: {row['executed']}")


def main() -> int:
    root = Path(__file__).resolve().parent
    checks = write_paper_results(root / "results")
    _print_results(checks)
    print("")
    print("Wrote results/report.md and results/metrics.json")
    return 0 if checks["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
