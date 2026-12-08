# Environment

Fresh machine setup (macOS or Linux, CPU only):

```
brew install uv            # or pip install uv; uv 0.11.31 was used
cd environment
UV_PYTHON=3.12 uv sync     # creates .venv from uv.lock: numpy 2.2.6, scipy 1.15.3, pytest 8.4.1
```

Data (not redistributed, GroupLens terms):

```
mkdir -p ../cache/datasets/movielens && cd ../cache/datasets/movielens
curl -sS -o ml-100k.zip https://files.grouplens.org/datasets/movielens/ml-100k.zip
shasum -a 256 ml-100k.zip   # 50d2a982c66986937beb9ffb3aa76efe955bf3d5c6b761f4e3a7cd717c6a3229
unzip ml-100k.zip ml-100k/u.data ml-100k/README
shasum -a 256 ml-100k/u.data  # 06416e597f82b7342361e41163890c81036900f418ad91315590814211dca490
```

Run the commands above from the folder two levels above the package (the default path is `../../cache/datasets/movielens/ml-100k/u.data` from the package), or set `ML100K_U_DATA` to the u.data file. Do not edit `src/sba.py`: it is sealed, and AMENDMENT-1.md routes the path through `scripts/run_extension_amend1.py` and the validator instead. Tests: `environment/.venv/bin/python -m pytest -q tests`.
