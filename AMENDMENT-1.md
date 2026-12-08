# Amendment 1: data path override

Date: 2026-12-06, after the sealed run, the validation and the clean rerun. The sealed files are not edited.

## Problem

The sealed `src/sba.py` (line 5) and `scripts/run_extension.py` (line 10) read u.data and the toolkit from absolute paths on the original laptop, and `validate/validate_extension.py` (line 15, not sealed) did the same for u.data. On any other machine the validator and the extension rerun steps in codex-tasks.json fail before computing anything.

## Change

- New file `scripts/run_extension_amend1.py`. It reads the u.data path from the environment variable `ML100K_U_DATA`, else `../../cache/datasets/movielens/ml-100k/u.data` relative to the package folder. It sets `sba.DATA` and the default argument of `sba.load_stream` to that path, puts `../../toolkit` on `sys.path`, then calls the sealed `run_extension.main(OUT_DIR)` unchanged. OUT_DIR must not exist.
- `validate/validate_extension.py`: the DATA constant now uses the same rule (`ML100K_U_DATA`, else the relative cache path). Nothing else in the validator changed.

Not changed: method, cohort (N_b 10,560 to 19,200, step 960), seeds, 200 null permutations, the 0.02 margin, the seal check and the u.data sha256 check (06416e597f82b7342361e41163890c81036900f418ad91315590814211dca490), which still run inside the sealed code. No result is replaced: results/extension/ stays the first output.

## Evidence (run 2026-12-06, u.data copied to a fresh temporary folder and passed through `ML100K_U_DATA`)

- Extension through the wrapper, under `prt heavy`, into results/amendment-1/extension: exit 0; extension.json sha256 134abff17ed30620a63f70b90160436c6d552640cf581ef562481dffd87ab99e, byte-identical to results/extension/extension.json; progress.jsonl differs only in the `seconds` field (10 of 10 lines). Log: results/amendment-1/extension-run.log.
- Validator with the override, under `prt heavy`, on results/extension/extension.json: passed, 161 of 161 checks, 5 of 5 corruptions rejected, mean D -0.0004, verdict supported. Record: results/amendment-1/validation.json (a copy check, not a superseding record; results/extension-validation.json passed and stands).
- With `ML100K_U_DATA` set to a missing file, both the wrapper and the validator stop with FileNotFoundError on that path, so the override is the path actually read.
- `prt check-seal`: PASS seal after the change.

## Not covered

`scripts/baseline.py` (not sealed, not in codex-tasks.json) still reads the toolkit from an absolute path; it writes the fixed file results/baseline.json and refuses to overwrite it, so it is not part of any Codex step.
