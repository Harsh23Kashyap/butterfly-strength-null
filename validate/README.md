# validate

`validate_extension.py`: a validator written from PROTOCOL.md and the paper only; it imports nothing from src/ or scripts/. It rebuilds each snapshot from u.data, counts butterflies a second way, recomputes r_s, the null (own seeds), D and the verdict. u.data comes from `ML100K_U_DATA`, else `../../cache/datasets/movielens/ml-100k/u.data` (AMENDMENT-1.md). Usage: `environment/.venv/bin/python -B validate/validate_extension.py results/extension/extension.json "$(mktemp -d)/validation.json"`. Saved record: results/extension-validation.json (161 of 161 checks).
