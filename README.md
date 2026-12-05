# Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes

Experiments for **Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes**.

One command calculates the summary figures and replays the repair loop. If a calculated number or a Table I outcome does not match **Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes**, the command fails.

## What you need

Python 3.9 or newer. No extra packages.

```bash
python3 --version
```

## Run the experiments

From this directory:

```bash
python3 -m unittest discover -s tests -v
python3 run_experiments.py
```

The first command checks the repair loop, equation (1), the sentinel, and the table arithmetic in **Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes**. The second command writes the results.

You should see:

```text
Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes
Paper results: PASS

Calculated from the recorded figures
  Helpers              105
  Private copies       250 TB
  Checkout-bound ratio 10
  Helper CPU total     5.25
Table I
  Helper exits: Present
  Instance restarts: Present
  Stop, then start: Present
  Node drained: Present
  Node lost: Present
  Instance deleted: Removed

Wrote results/report.md and results/metrics.json
```

The unit tests should report `OK`.

Open `results/report.md` for the tables. `results/metrics.json` is the same run in JSON.

## What the program calculates

**Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes** records the production checkout bounds, the helper cost, the tree size, and the node shape. This program calculates the derived totals from those figures.

| Result in Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes | How this program gets it |
| --- | --- |
| 105 helpers | `7 × 15` |
| 250 TB | `100 × 2.5 TB` |
| Ratio 10 of the stated checkout bounds | `10 min / 1 min`, the about-10-minute private copy divided by the under-1-minute bound |
| 5.25 CPU | `0.05 × 105`. **Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes** states 0.05 CPU for each helper and 105 helpers |
| Under 5 s is inside the cold bound | `5 < 60` |
| 105 is inside the pod limit | `105 < 200` |
| Table I, Present or Removed | The repair loop is run for each event |
| Equation (1) | `C(d_prev, d) / C(d_prev)`, with the one-half ratio and four observations |
| Sentinel | A failed lower-layer write is allowed; a successful one, or a bind outside the peer group, removes the helper and keeps the intent |

The about-10-minute private copy, the under-1-minute first sandbox, the under-5-second warm sandbox, and the 0.05 CPU helper cost are the production outcomes in **Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes**. The program calculates every total derived from those outcomes, then checks the result.

This program does not copy a 2.5 TB tree and does not re-time the production cluster. Those measurements were taken on the cluster described in **Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes**.

## Files

```
README.md                 this guide
requirements.txt          no third-party packages
run_experiments.py        calculates and writes the results
bindmount/
  paper.py                Table I and Table II cells
  verify.py               calculates the summary numbers and replays Table I
  report.py               writes results/report.md and results/metrics.json
  fabric.py               repair loop, equation (1), and the sentinel
tests/
  test_paper_arithmetic.py
  test_repair.py
results/                  created by run_experiments.py
```
