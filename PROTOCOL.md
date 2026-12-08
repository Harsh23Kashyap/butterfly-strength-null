# Protocol: is r_s distinguishable from a strength-shuffle null?

## Status at registration

UNRUN; locally frozen on 2026-12-06 by `prt seal`. Nothing in the evaluation cohort has been computed.

## Question

In the MovieLens 100k stream, does the strength assortativity localization factor r_s of arXiv 2111.12217v1 (Section 3.1) differ from the value produced by the user and item strength marginals alone?

## Hypothesis

r_s minus the mean r_s of a strength-shuffle null lies within plus or minus 0.02 on held-out snapshots: positive r_s is produced by the right skew of |S_u minus S_i| under the marginals, not by pairing of similar strengths. Development-slice values (exposure ledger): observed minus null between minus 0.0045 and plus 0.0045 at 20 of 20 snapshots, edge unit.

## Data

MovieLens 100k u.data, sha256 06416e597f82b7342361e41163890c81036900f418ad91315590814211dca490, read from the shared cache. Records sorted by timestamp, stable; a burst is one unique timestamp (49,282 bursts).

## Evaluation cohort

Rule fixed now: 10 snapshots at N_b = 10,560, 11,520, ..., 19,200 (step 960), 20,839 to 38,590 edges. Development slice used before the seal: N_b = 480 to 9,600 (step 480). Snapshots are cumulative, so every evaluation graph contains the development edges; the held-out part is the later 9,600 bursts and the larger graphs. Ten is the smallest count that clears the precision floor in the Analysis plan.

## Methods

src/sba.py: per-edge butterfly counts from (A A^T A)[u,i] minus deg(u) minus deg(i) plus 1 on the binary user by item matrix (scipy.sparse, integers); strengths are rating sums over the whole snapshot; delta = |S_u minus S_i| over edges in at least one butterfly; F1 to F4 and r_s per Equations 1 to 4. Runner: scripts/run_extension.py, which checks the seal and the data hash and refuses to write into an existing results/extension directory.

## Control

Strength-shuffle null, equally informed: the same butterfly edges and the same two strength multisets, with item-end strengths randomly permuted across edges, 200 permutations per snapshot, seed = N_b. It keeps everything r_s sees except the pairing.

## Primary endpoint

D_k = r_s (edge unit) minus the null mean r_s, per snapshot k. Target for "supported": the 90 percent interval of mean D (t with 9 degrees of freedom, 1.833 times the standard error) inside (minus 0.02, 0.02) and |D_k| < 0.02 at 9 or more of 10 snapshots.

## Analysis plan

- Independent unit: the snapshot. Snapshots are nested and autocorrelated, so the interval is treated as descriptive, not as a test over independent samples; no clustering beyond that.
- Equivalence margin for a tie with the null: 0.02, about one tenth of the reported r_s band and 10 times the development null standard deviation (median 0.0018, maximum 0.0023 over 20 snapshots).
- Minimum detectable effect and sample size: development D had standard deviation 0.0019 (edge unit) and 0.0074 (per-butterfly). With n = 10 the half-width is 1.833 times 0.0074 divided by the square root of 10, about 0.0043, under the 0.02 margin even at the larger spread; n = 5 would give about 0.0071 under t with 4 degrees of freedom (2.132), but 5 points leave a single outlier able to decide the 9 of 10 style count, so 10 is kept.
- Discordant-pair floor: not applicable (no paired binary outcomes).
- Verdict rule: "supported" as above; "refuted" if the lower 90 percent bound of mean D is at least 0.02; otherwise "inconclusive".
- Seeds: numpy default_rng(N_b) per snapshot.

## Secondary measures

- D_k in the per-butterfly unit.
- Mechanism check: Pearson correlation of paired strengths (S_u, S_i) over butterfly edges per snapshot. The mechanism is consistent if |rho| < 0.1 at 9 or more of 10 snapshots; a supported primary with |rho| at or above 0.1 is reported as a mechanism mismatch.
- Observed r_s against the reported band [0.15, 0.2].

## Costs

Estimated under 1 minute of CPU on the laptop; no downloads beyond u.data (4.9 MB zip).

## Rerun tolerance

Butterfly counts and observed r_s must match exactly on a clean rerun (deterministic). Null means must match exactly with the same seeds; with different seeds, within 0.002.

## Failure handling

A seal or data-hash failure stops the run with no output. A crash keeps results/extension/progress.jsonl and the log; any correction is written as AMENDMENT-1.md with a new output directory, never by editing the sealed files.

## Validation scope

One stream (ML100k), one null, cumulative snapshots past the paper's analysed prefix. Results say nothing about the other six streams, about the authors' Java implementation, or about the counting unit the authors used.

## Unrun

- The sealed run: `cd <workspace>/toolkit && python3 -m prt heavy -- ./environment/.venv/bin/python ./scripts/run_extension.py`
- Degree-preserving edge-swap null (IDEAS.md candidate 3) and snapshot-count sensitivity (candidate 4).
- The other six streams of the paper.
