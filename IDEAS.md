# Ideas

## Candidates

1. Strength-shuffle null for r_s: on each snapshot, permute item-end strengths across butterfly edges (both marginals kept, pairing broken) and compare r_s with the null distribution. Cost: seconds per snapshot.
2. Counting-unit sensitivity: report r_s under each-edge-once and per-butterfly weighting of F(delta) on the same snapshots, to bound how much the unresolved definition moves the headline value.
3. Degree-preserving bipartite edge-swap null: rewire edges with degrees fixed and recount butterflies; a stronger null that also changes the butterfly set. Cost: a butterfly recount per swap sample, still seconds on ML100k.
4. Snapshot-count sensitivity: recompute with 10 and 40 snapshots to test the paper's statement that the number of points changes only smoothness.

## Novelty check

Not searched (quick depth). The closest paper met in the reading is the one reproduced, arXiv 2111.12217v1, whose Section 3 makes the marginal-distribution critique of the Pearson assortativity coefficient (Newman's r) without applying a null model to r_s itself.

## Chosen hypothesis

Candidate 1, with candidate 2 as a secondary measure. Mechanism: r_s above zero is produced by the right skew of |S_u minus S_i| given the user and item strength marginals, not by users tending to rate items of similar strength. Prediction if the mechanism holds: on held-out ML100k snapshots, observed r_s minus the mean r_s of 200 strength shuffles lies within plus or minus 0.02, and the Pearson correlation of paired strengths over butterfly edges is near zero. Prediction if it fails: observed minus null is at least 0.02, meaning pairing adds similarity beyond the marginals. The two outcomes differ by 10 times the null standard deviation measured on the development slice (about 0.002), so they can be told apart.
