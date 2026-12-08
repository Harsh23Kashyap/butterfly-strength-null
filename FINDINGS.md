# Findings

Paper: "Scale-Invariant Strength Assortativity of Streaming Butterflies", Sheshbolouki and Özsu, arXiv 2111.12217v1. Stream: MovieLens 100k (GroupLens), one of the seven streams in the paper. Python reimplementation of the localization factor r_s from Section 3.1; the authors released no code.

## Primary result

On 10 held-out cumulative snapshots (N_b = 10,560 to 19,200 bursts, 20,839 to 38,590 edges), the observed r_s (each butterfly edge counted once) sits within 0.02 of a strength-shuffle null at 10 of 10 snapshots. The mean difference D (observed minus null mean) is -0.0004, with a 90 percent interval of -0.0019 to 0.0011. Under the rule sealed before the run, the verdict is "supported": in this stream, r_s carries no signal beyond what the two strength distributions produce when paired at random. Label: actual local execution, locally frozen protocol.

## Control

The null keeps the same butterfly edges and the same user and item strength multisets, and permutes item-end strengths across edges (200 permutations per snapshot, seed N_b). Null mean r_s ranged from 0.0514 to 0.0792 over the 10 snapshots. Observed r_s ranged from 0.054 to 0.081.

## Secondary measures

- Per-butterfly unit (each edge weighted by its butterfly count): D from 0.0126 to 0.0200, with |D| < 0.02 at 9 of 10 snapshots.
- Mechanism check: the Pearson correlation of paired strengths (S_u, S_i) over butterfly edges ranged from -0.172 to -0.164, with |rho| < 0.1 at 0 of 10 snapshots. The sealed protocol therefore reports the supported primary as a mechanism mismatch. The pairing is not random, since the strengths are mildly disassortative, but r_s does not register that pairing.

## What failed

- The reported r_s band did not reproduce. The paper reports 0.15 <= r_s <= 0.2 at almost all snapshots (Section 4.1, Figure 4). On the paper's own 9,600-burst prefix, our r_s at snapshot 20 is 0.0503 (edge unit), and 3 of 20 snapshots fall in [0.13, 0.22]. In the per-butterfly unit, 6 of 20 do. On the held-out snapshots, 0 of 10 fall in [0.15, 0.2] in either unit. Two further readings of delta (signed strength difference, absolute degree difference) did not reach the band either. We read this as a difference in setup, most likely in how F(delta) is counted or how strength is scoped, and the text does not settle either point. We do not read it as an error in the paper.
- The data handling did reproduce exactly: 49,282 bursts, 18,696 edges and 6,492,834 butterflies at snapshot 20 (Table 2).

## Checks on the result

- Separately implemented local validation: an independent script that imports no producer code passed 161 of 161 checks and rejected 5 of 5 planted corruptions. With its own null seeds it recomputed a mean D of -0.00045, with the same verdict.
- Clean rerun in the same locked environment: 307 of 307 compared fields matched exactly, and the output file was byte-identical.

## Limits

- One stream of seven, one null model, and cumulative snapshots that extend past the paper's analysed prefix. The 10 snapshots are nested and autocorrelated, so the interval is descriptive, not a test over independent samples.
- Because the r_s band did not reproduce, the null comparison is made against our r_s, not the authors' values. If their counting choice differs, their r_s could separate from the null where ours does not.
- No later literature was searched, so we have not checked whether a null for r_s has been reported elsewhere.

## Unrun

- Degree-preserving edge-swap null and snapshot-count sensitivity (IDEAS.md candidates 3 and 4).
- The other six streams (MovieLens 1m, Ciao, Epinions, WikiLens, Amazon, Yahoo).
- A rerun of the baseline script, which writes to a fixed path and sits outside the sealed protocol.
