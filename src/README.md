# src

`sba.py`: stream loading (stable timestamp sort, one burst per unique timestamp), cumulative snapshots, butterfly counting, the r_s embedding (Equations 1 to 4 of arXiv 2111.12217v1) in the edge and per-butterfly units, and the strength-shuffle null. Sealed in results/freeze.json; do not edit. Tests: `environment/.venv/bin/python -m pytest -q tests` from the package folder.
