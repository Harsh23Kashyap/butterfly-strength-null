# Claims

Every sentence and number intended for the site or the email, with its evidence. Paper: arXiv 2111.12217v1.

## C1

On 10 held-out MovieLens 100k snapshots (20,839 to 38,590 edges), r_s sits within 0.02 of a strength-shuffle null at 10 of 10 snapshots.

- Label: actual local execution
- Evidence: results/extension/extension.json#/summary/snapshots_within_margin, results/extension/extension.json#/snapshots
- Display values: 10, 100k, 20,839, 38,590, 0.02

## C2

The mean observed minus null difference is -0.0004, 90 percent interval -0.0019 to 0.0011; the sealed verdict is supported.

- Label: actual local execution
- Evidence: results/extension/extension.json#/summary/mean_D_edge, results/extension/extension.json#/summary/ci90_D_edge, results/extension/extension.json#/summary/verdict, results/freeze.json
- Display values: -0.0004, 90, -0.0019, 0.0011

## C3

Null mean r_s ranged from 0.0514 to 0.0792 and observed r_s from 0.054 to 0.081 over the 10 snapshots.

- Label: actual local execution
- Evidence: results/extension/extension.json#/snapshots
- Display values: 0.0514, 0.0792, 0.054, 0.081, 10

## C4

Weighting each edge by its butterfly count, the difference is 0.0126 to 0.0200, within 0.02 at 9 of 10 snapshots.

- Label: actual local execution
- Evidence: results/extension/extension.json#/snapshots
- Display values: 0.0126, 0.0200, 0.02, 9, 10

## C5

Paired strengths correlate at -0.172 to -0.164 (Pearson), so |rho| < 0.1 at 0 of 10 snapshots: a mechanism mismatch under the sealed rule.

- Label: actual local execution
- Evidence: results/extension/extension.json#/snapshots, PROTOCOL.md
- Display values: -0.172, -0.164, 0.1, 0, 10

## C6

The reported band 0.15 <= r_s <= 0.2 did not reproduce: r_s is 0.0503 at snapshot 20 of the paper's prefix, 3 of 20 snapshots in [0.13, 0.22] (6 of 20 per-butterfly), 0 of 10 held-out snapshots in [0.15, 0.2].

- Label: actual local execution
- Evidence: results/baseline.json, BASELINE_FIDELITY.md, results/extension/extension.json#/snapshots
- Display values: 0.15, 0.2, 0.0503, 20, 3, 0.13, 0.22, 6, 0, 10

## C7

Data handling reproduced Table 2 exactly: 49,282 bursts, 18,696 edges and 6,492,834 butterflies at snapshot 20 (9,600 bursts).

- Label: actual local execution
- Evidence: results/baseline.json, BASELINE_FIDELITY.md
- Display values: 49,282, 18,696, 6,492,834, 20, 9,600, 2

## C8

An independent validator passed 161 of 161 checks and rejected 5 of 5 planted corruptions; with its own null seeds the mean difference was -0.00045.

- Label: separately implemented local validation
- Evidence: results/extension-validation.json
- Display values: 161, 5, -0.00045

## C9

A clean rerun matched 307 of 307 compared fields exactly, with a byte-identical output file.

- Label: clean rerun
- Evidence: results/rerun.json
- Display values: 307

## C10

Scope: 1 of 7 streams, 1 null model, 200 permutations per snapshot; the degree-preserving null and the other six streams are unrun.

- Label: unrun
- Evidence: PROTOCOL.md, results/extension/extension.json#/summary/null_perms
- Display values: 1, 7, 200, six
