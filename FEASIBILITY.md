# Feasibility

Checked 2026-12-06 on the Apple laptop (CPU only).

- Tools: uv 0.11.31 (Homebrew), Python 3.12.13 managed by uv, numpy 2.2.6, scipy 1.15.3, pytest 8.4.1. Lockfile: environment/uv.lock, from environment/pyproject.toml.
- Install commands used: `cd environment && UV_PYTHON=3.12 uv lock && UV_PYTHON=3.12 uv sync`.
- Input: MovieLens 100k, https://files.grouplens.org/datasets/movielens/ml-100k.zip, zip sha256 50d2a982c66986937beb9ffb3aa76efe955bf3d5c6b761f4e3a7cd717c6a3229, u.data sha256 06416e597f82b7342361e41163890c81036900f418ad91315590814211dca490, 100,000 lines. Stored in the shared cache (cache/datasets/movielens), not in the package.
- Preflight: 6 of 6 unit tests pass (brute-force butterfly count on a random 8 by 8 graph, K2,2, embedding sums, snapshot points, runner refuses an existing output directory, runner refuses a broken seal). Burst count 49,282 and prefix edges 18,696 match Tables 1 and 2.
- Cost: the 20-snapshot baseline with 50 null permutations per snapshot took 2.5 s wall time through `prt heavy`. The sealed run (10 snapshots, 200 permutations each, graphs of 20,839 to 38,590 edges) is estimated at under a minute; unrun.
- No third-party code, no model weights, no credentials needed.
