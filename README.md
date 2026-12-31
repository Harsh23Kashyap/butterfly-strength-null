# Strength assortativity of streaming butterflies: a null check

[Open the interactive study](https://harsh23kashyap.github.io/butterfly-strength-null/)

An independent study of "Scale-Invariant Strength Assortativity of Streaming Butterflies" (Aida Sheshbolouki and M. Tamer Özsu, arXiv 2111.12217v1); not affiliated with or endorsed by its authors. Built by Harsh Kashyap.

## Question

The paper reports that the localization factor r_s (Section 3.1) stays between 0.15 and 0.2 across snapshots of seven bipartite streams. Does r_s on MovieLens 100k carry signal beyond what the user and item strength distributions give when they are paired at random?

## Finding

On 10 held-out cumulative snapshots (N_b = 10,560 to 19,200 bursts, 20,839 to 38,590 edges), observed r_s (each butterfly edge counted once) sits within 0.02 of a strength-shuffle null at 10 of 10 snapshots. Mean difference D (observed minus null mean) is -0.0004, 90 percent interval -0.0019 to 0.0011. Under the rule sealed before the run, the verdict is "supported": r_s matches the null.

- Control: the null keeps the butterfly edges and both strength multisets and permutes item-end strengths (200 permutations per snapshot). Null mean r_s ranged from 0.0514 to 0.0792; observed r_s ranged from 0.054 to 0.081.
- Per-butterfly unit: |D| < 0.02 at 9 of 10 snapshots.
- Mechanism check: the Pearson correlation of paired strengths ranged from -0.172 to -0.164 (|rho| < 0.1 at 0 of 10), so the sealed protocol reports the result as a mechanism mismatch. The pairing is mildly disassortative, but r_s does not register it.

## Reproduced, extended, built

- Reproduced exactly: data handling on the paper's 9,600-burst prefix, 49,282 bursts, 18,696 edges and 6,492,834 butterflies at snapshot 20 (Table 2).
- Not reproduced: the r_s band. Our r_s at snapshot 20 is 0.0503 (edge unit); 3 of 20 prefix snapshots fall in [0.13, 0.22]. We read this as a difference in setup (how F(delta) is counted or how strength is scoped), which the text does not settle, not as an error in the paper.
- Extended and measured: the strength-shuffle null on 10 held-out snapshots, under a protocol sealed before the run.
- Built: a static site with one chart (observed r_s against the null mean with a 2 sd band), and a snapshot bench with a unit toggle, a compare picker and an evidence export.

## Run it

```
cd environment && UV_PYTHON=3.12 uv sync && cd ..
environment/.venv/bin/python -m pytest -q tests
environment/.venv/bin/python -B validate/validate_extension.py results/extension/extension.json "$(mktemp -d)/validation.json"
environment/.venv/bin/python -B -c "import sys; sys.path.insert(0, 'scripts'); import run_extension; run_extension.main(sys.argv[1])" "$(mktemp -d)/extension"
cd website && npm ci && npm run build && npm run check && npm run preview
```

The data (MovieLens 100k u.data) is not redistributed; environment/README.md gives the download and sha256. The validator and `scripts/run_extension_amend1.py` read it from `ML100K_U_DATA` if set, else `../../cache/datasets/movielens/ml-100k/u.data` relative to this folder (AMENDMENT-1.md). The tests use small synthetic graphs and need no data.

## Evidence labels

Baseline and extension: actual local execution, locally frozen. Validator: separately implemented local validation (161 of 161 checks, 5 of 5 planted corruptions rejected). Rerun: clean rerun (307 of 307 fields exact). Site: locally QA checked (40 of 40). Deployment: awaiting deployment.

## Limits

One stream of seven, one null model, and nested, autocorrelated snapshots, so the interval is descriptive. The null is compared against our r_s, not the authors' values; under their counting choice r_s could separate from the null where ours does not. No later literature was searched.

## Licenses and credits

Our code is MIT (LICENSE). Data terms and third-party tools are in DATA_AND_LICENSES.md and THIRD_PARTY_NOTICES.md.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
