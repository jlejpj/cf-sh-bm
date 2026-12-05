# Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes

Results for Credential-Free Self-Healing Bind Mounts
for Concurrent Monorepo Sandboxes.
This program calculates the helper count, the private-copy total,
and the ratio of the stated checkout bounds, and it executes the
repair loop, equation (1), and the sentinel.
The run stops if a calculated number or a Table I outcome does not
match Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes.

Result: **PASS**.

## Table II. Production comparison on a 2.5 TB tree

| Measure | Private copy | This fabric |
| --- | --- | --- |
| First sandbox | about 10 min | under 1 min |
| Next sandbox, clone local | one checkout only | under 5 s |
| Sandboxes per instance | 1 | 15 |
| After a Table I event | check out again | no developer step |
| Edits if the clone is new | on the private copy | kept on upper layer |
| Helper CPU | none | about 0.05 each |

## Calculated from the recorded figures

| Quantity | Calculated | Reported |
| --- | ---: | ---: |
| Helpers on a full node | 105 | 105 |
| Private copies of a 2.5 TB tree, 100 developers (TB) | 250 | 250 |
| Ratio of the stated checkout bounds (10 min / 1 min) | 10 | about 10 min / under 1 min |
| CPU for the calculated helper count | 5.25 | 0.05 CPU each, 105 helpers |

The helper count is 7 × 15. The private-copy total is 100 × 2.5 TB.
The time ratio uses the about-10-minute private copy and the
under-1-minute bound in Credential-Free Self-Healing Bind Mounts
for Concurrent Monorepo Sandboxes. The warm path is the
under-5-second bound, which is shorter than the one-minute bound.
The CPU row is 0.05 × 105.
Credential-Free Self-Healing Bind Mounts for Concurrent Monorepo
Sandboxes states the per-helper cost and the helper count.

## Table I. Events the repair loop absorbs

Each row is the sandbox state after the repair loop runs.

| Event | Executed | Reported |
| --- | --- | --- |
| Helper exits | Present | Present |
| Instance restarts | Present | Present |
| Stop, then start | Present | Present |
| Node drained | Present | Present |
| Node lost | Present | Present |
| Instance deleted | Removed | Removed |

## Equation (1)

P(d | d_prev) = C(d_prev, d) / C(d_prev).
A clone is prepared only when that ratio is at least one half,
the preceding digest has been seen at least four times, and the
node does not already hold the digest. Preparing a clone does not
create an intent. At most one prepared clone is kept per session.
An unused prepare is deleted when the session ends.

## Sentinel

A write that fails on the lower layer is not a violation.
A write that succeeds there, or a bind that leaves the peer group,
removes the helper, keeps the intent, and raises an alert.
The next repair pass rebuilds the propagation from the digest.

## What this run is

The checkout times, the helper cost of about 0.05 CPU, and the
failure outcomes are the production figures in Credential-Free
Self-Healing Bind Mounts for Concurrent Monorepo Sandboxes.
This program calculates the helper count, the 250 TB private-copy
total, and the ratio of the stated time bounds, and it executes
the control rules. It does not copy a 2.5 TB tree and does not
re-time the production cluster.
