# Baseline fidelity

Written 2026-12-06 before the r_s baseline ran. The burst count was checked first, as a data load check: u.data has 49,282 unique timestamps (Table 1 gives 49,282 bursts) and the first 9,600 bursts hold 18,696 edges (Table 2 gives 18,696). No author outputs, logs or code are released, so the baseline is the smallest run that shows the reported values: MovieLens 100k, the 9,600-burst prefix, 20 snapshots, development slice only.

## Reported

- Table 2 (paper page 11): at the 20th ML100k snapshot, |E| = 18,696, N_b = 9,600, 6,492,834 butterflies.
- Section 4.1 and Figure 4 (pages 12 to 13): r_s between 0.15 and 0.2 "in all graphs at almost all time points"; Pr(delta <= mu) about 0.7 and Pr(mu < delta <= mu + sigma) about 0.25.

## Ours

- Python 3.12.13, numpy 2.2.6, scipy 1.15.3 (environment/uv.lock); the paper used Java. Per-edge butterfly counts come from the matrix identity b(u,i) = (A A^T A)[u,i] minus deg(u) minus deg(i) plus 1 on the binary user by item matrix, not from the authors' listing algorithm.
- Records sorted by timestamp with a stable sort (ties keep file order); a burst is one unique timestamp; snapshots at N_b = 480, 960, ..., 9,600.
- Strength is computed over the whole snapshot; delta = |S_u minus S_i| over edges in at least one butterfly.
- The counting unit of F(delta) is not settled by the text, so both are computed: "edge" (each butterfly edge once) and "per-butterfly" (each edge weighted by its butterfly count). The variant whose r_s matches the band is reported as the reproduction; both are kept.

## Tolerance

- Butterfly count at snapshot 20: exact match (0 difference) required, since it is deterministic.
- r_s: at least 17 of 20 snapshots inside [0.13, 0.22], the reported band widened by 0.02 on each side for reading values off a plot. Fewer than 17 of 20 under both counting units is a discrepancy.
- Pr(delta <= mu) at snapshot 20 within 0.65 to 0.75.

## Verdict

Run 2026-12-06 (actual local execution, development slice only): `scripts/baseline.py` through `prt heavy`, 2.5 s wall time; output results/baseline.json, log results/logs/baseline.log.

- Butterfly count at snapshot 20: 6,492,834, an exact match with Table 2; edges 18,696, also exact. Within tolerance.
- r_s, edge unit: 3 of 20 snapshots inside [0.13, 0.22]; at snapshot 20 r_s = 0.0503 and Pr(delta <= mu) = 0.550. Outside tolerance.
- r_s, per-butterfly unit: 6 of 20 snapshots inside [0.13, 0.22]; at snapshot 20 r_s = 0.0413. Outside tolerance.
- Two further readings of delta probed at N_b = 960, 4,800 and 9,600 (results/logs/baseline-variants.log): signed S_u minus S_i gives r_s 0.0216 (edge) at snapshot 20, and absolute degree difference gives 0.0432; neither reaches the band.

Verdict: discrepancy. The data handling reproduces exactly (burst count, edge count, butterfly count), but r_s from the Section 3.1 definition as written is 0.11 to 0.19 at snapshots 1 to 5 and between 0.043 and 0.075 at snapshots 6 to 20, under 4 readings of the definition. Decision: keep the most literal reading (absolute strength difference, whole-snapshot strength, each butterfly edge counted once) as the primary unit, report the per-butterfly unit as secondary, and do not tune the definition toward the reported band. The discrepancy is itself a finding to report, labelled with the unresolved counting questions in READ_COVERAGE.json.

The first baseline run used a dense numpy product, which printed spurious matmul RuntimeWarnings from the macOS BLAS; src/sba.py was then switched to an integer scipy.sparse product, which gives the same 6,492,834 at snapshot 20 (checked with a one-line run after the edit; the unit tests also compare it with brute-force counting). The sealed runner uses the sparse version.
