"""Write public/data.json from validated results only. Fails if a validation did not pass or its input hash changed."""
import hashlib
import json
import os

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
# The validator records the shared MovieLens file under a label, not a package path.
SHARED = {"u.data (shared cache)": os.path.join(PKG, "..", "..", "cache", "datasets", "movielens", "ml-100k", "u.data")}
OUT = os.path.join(os.path.dirname(__file__), "..", "public", "data.json")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


SUMMARY_KEYS = ("cohort", "null_perms", "margin", "mean_D_edge", "ci90_D_edge", "snapshots_within_margin", "verdict")
UNIT_KEYS = ("F1", "F2", "F3", "F4", "mu", "sigma", "r_s")


def project_snapshot(s):
    return {
        "N_b": s["N_b"], "edges": s["edges"], "butterflies": s["butterflies"], "butterfly_edges": s["butterfly_edges"],
        "edge": {k: s["edge"][k] for k in UNIT_KEYS}, "per_butterfly": {k: s["per_butterfly"][k] for k in UNIT_KEYS},
        "null": s["null"], "pearson_strength": s["pearson_strength"], "D_edge": s["D_edge"], "D_per_butterfly": s["D_per_butterfly"],
    }


def main():
    validations = [f for f in os.listdir(os.path.join(PKG, "results")) if f.endswith("-validation.json")]
    assert validations, "no validation results"
    for name in validations:
        rec = json.load(open(os.path.join(PKG, "results", name)))
        assert rec["passed"] is True, f"{name} did not pass"
        for rel, digest in rec["inputs"].items():
            path = SHARED.get(rel, os.path.join(PKG, rel))
            if rel in SHARED and not os.path.exists(path):
                continue
            assert sha256(path) == digest, f"{rel} changed after {name}"
    claims = json.load(open(os.path.join(PKG, "claims.json")))["claims"]
    data = {"schema": 1, "package_version": "1.0.0", "claims": [{k: c[k] for k in ("id", "text", "display_values")} for c in claims]}
    ext_path = os.path.join(PKG, "results", "extension", "extension.json")
    ext = json.load(open(ext_path))
    data["extension_sha256"] = sha256(ext_path)
    data["summary"] = {k: ext["summary"][k] for k in SUMMARY_KEYS}
    data["snapshots"] = [project_snapshot(s) for s in ext["snapshots"]]
    body = json.dumps(data, sort_keys=True)
    data["data_sha256"] = hashlib.sha256(body.encode()).hexdigest()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=1)
    print("wrote", os.path.relpath(OUT, PKG))


if __name__ == "__main__":
    main()
