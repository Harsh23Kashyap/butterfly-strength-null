# Gap

## Demonstrated

Sheshbolouki and Özsu (arXiv 2111.12217v1, Section 4.1, Figures 3 and 4) define the strength assortativity localization factor r_s = Pr(delta <= mu) minus 0.5, where delta is the strength difference across an edge that belongs to at least one butterfly, and report 0.15 <= r_s <= 0.2 at almost all of 20 burst-based snapshots in seven user-item rating streams (MovieLens 100k, MovieLens 1m, Ciao, Epinions, WikiLens, Amazon, Yahoo). Each stream is analysed on a prefix holding up to about 6.5 million butterflies; for ML100k that is 9,600 bursts, 18,696 edges and 6,492,834 butterflies (Table 2). Strength is the sum of rating weights. The paper argues (Section 3, Figure 1) that the Pearson assortativity coefficient reflects the two marginal strength distributions rather than pairwise similarity.

## Reproducible here

ML100k is public (GroupLens), small, and the stream model is fully specified. The burst count (49,282), the 9,600-burst prefix size (18,696 edges) and the butterfly count at snapshot 20 (6,492,834) reproduce exactly on a laptop CPU in seconds (BASELINE_FIDELITY.md). The r_s value does not: under the literal definition it is 0.0503 at snapshot 20 and inside [0.13, 0.22] at 3 of 20 snapshots.

## Weakness

r_s is compared with 0, the value for a symmetric delta distribution, but no null model is reported. An absolute difference of two independent positive quantities is right-skewed, so Pr(delta <= mean) above 0.5 can arise with no pairwise strength mixing at all. On the development slice, shuffling item strengths across butterfly edges (keeping both marginals, breaking the pairing) gives r_s within 0.0045 of the observed value at all 20 snapshots (edge unit). The same critique the paper makes of Pearson r may apply to r_s. The counting unit of F(delta) is also not fixed by the text (READ_COVERAGE.json, open questions).

## Prior work

In the pages read, the paper contrasts r_s only with the Pearson coefficient (Newman's assortativity) on Epinions, Figure 1. No comparison with a degree-preserving or strength-preserving null appears in Section 4.1. Later work was not searched at quick depth.

## Outcomes

- Useful: on held-out snapshots, r_s is shown equivalent to its strength-shuffle null within 0.02 (r_s carries no pairwise mixing signal in this stream), or shown to exceed it by at least 0.02 (r_s does carry one).
- Tie: the 90 percent interval of the observed minus null difference straddles 0.02 or minus 0.02; reported as inconclusive.
- Failure: the runner cannot reproduce the development-slice butterfly counts, or the seal check fails.
