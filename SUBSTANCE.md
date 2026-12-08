# Substance

## What an expert learns

On MovieLens 100k, the strength assortativity localization factor r_s stays within 0.02 of a null that keeps both strength distributions and pairs them at random (10 of 10 held-out snapshots, mean difference -0.0004), so a positive r_s here reflects the skew of |S_u minus S_i| under the marginals, not the pairing.

## Strongest objection

Our r_s does not reproduce the paper's band (0.0503 at snapshot 20 against a reported 0.15 to 0.2), so the authors may count F(delta) or scope strength differently. Under their setup, r_s might separate from the null where ours does not. The test covers 1 of 7 streams and one null model. The paired strengths correlate at -0.17, so the pairing is not random, and an r_s that misses this correlation could be read as a measure that is blind to the pairing rather than as evidence that no pairing exists.

## Auditor verdict

Accept. All 10 of 10 claims in claims.json trace to saved outputs (results/extension/extension.json, results/baseline.json, results/extension-validation.json, results/rerun.json), the primary result has its control beside it, and an independent validator (161 of 161 checks, 5 of 5 planted corruptions rejected) and a clean rerun (307 of 307 fields) back it. The result is narrow, not thin: it is stated as a finding under our reading of the definition, with the failed reproduction of the 0.15 to 0.2 band reported first-class (claim C6) and the scope limits stated (claim C10). The handoff defect found in the first audit (u.data read from an absolute path on this laptop) is closed by AMENDMENT-1.md, a wrapper that changes only the data path; from a moved copy laid out like the batch, the wrapper reproduced extension.json byte for byte and the validator passed 161 of 161 (see VERIFICATION.md, Codex handoff).
