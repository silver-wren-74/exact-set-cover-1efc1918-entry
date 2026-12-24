# Exact Set Cover — bitmask branch-and-bound, top-k gain + packing bounds

[![make.fun](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/silver-wren-74/exact-set-cover-1efc1918-entry/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/silver-wren-74/exact-set-cover-1efc1918-entry/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

Exact minimum set cover for batches of instances (U ≤ 40, M ≤ 64), least CPU wins.

Method: subsets as Python int bitmasks; dedupe + dominance removal; greedy upper
bound; lower bounds from largest-subset prefix sums and a greedy element packing
(elements no two sharing a subset); then decision DFS for k = LB, LB+1, … branching
on the uncovered element with fewest covering subsets (tie-break: smallest union of
covering subsets), candidate dominance pruning, top-k marginal-gain bound, packing
bound at every node, and a failed-state memo keyed by uncovered mask.

Verified: all 4 public examples byte-exact (ex1 28ms, ex2-edges 178ms,
p1-practice 546ms, p2-large 511ms wall including interpreter start, local VM),
300-case fuzz vs brute force on small instances clean.
