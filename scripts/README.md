# scripts

- `baseline.py`: the reproduction on the 9,600-burst prefix. Writes results/baseline.json and refuses to overwrite it.
- `run_extension.py`: the sealed extension run on the 10 held-out snapshots. `main(out_dir)` refuses an existing output folder and a broken seal. It reads u.data and the toolkit from absolute paths on the original laptop, so run it through the wrapper below.
- `run_extension_amend1.py` (AMENDMENT-1.md): calls the sealed `run_extension.main` with u.data from `ML100K_U_DATA`, else `../../cache/datasets/movielens/ml-100k/u.data`, and the toolkit at `../../toolkit`. Example: `PYTHONPATH=../../toolkit environment/.venv/bin/python -B scripts/run_extension_amend1.py "$(mktemp -d)/extension"`.
