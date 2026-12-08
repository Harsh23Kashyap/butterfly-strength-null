"""Check an exported evidence stub against the saved site data and claims.json. Exit 0 only if every field matches."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(HERE, "..", "public", "data.json")


def main(path):
    stub = json.load(open(path))
    data = json.load(open(DATA))
    claims = {c["id"] for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for key in ("package_version", "data_sha256"):
        if stub.get(key) != data[key]:
            problems.append(f"{key} does not match data.json")
    missing = [c for c in stub.get("claim_ids", []) if c not in claims]
    if not stub.get("claim_ids") or missing:
        problems.append(f"claim ids missing or unknown: {missing}")
    unit = stub.get("unit")
    if unit not in ("edge", "per_butterfly"):
        problems.append(f"unknown unit {unit}")
    by_nb = {s["N_b"]: s for s in data["snapshots"]}
    for role in ("selected", "compared"):
        row = stub.get(role) or {}
        snap = by_nb.get(row.get("N_b"))
        if snap is None or unit not in ("edge", "per_butterfly"):
            problems.append(f"{role}: snapshot {row.get('N_b')} not in data.json")
            continue
        want = {"N_b": snap["N_b"], "edges": snap["edges"], "butterflies": snap["butterflies"], "r_s": snap[unit]["r_s"],
                "null_mean": snap["null"][unit]["mean"], "null_sd": snap["null"][unit]["sd"],
                "difference": snap["D_edge"] if unit == "edge" else snap["D_per_butterfly"]}
        for k, v in want.items():
            if row.get(k) != v:
                problems.append(f"{role}.{k} is {row.get(k)}, data.json has {v}")
    if stub.get("margin") != data["summary"]["margin"]:
        problems.append("margin does not match")
    sel = by_nb.get((stub.get("selected") or {}).get("N_b"))
    if sel and unit in ("edge", "per_butterfly"):
        d = sel["D_edge"] if unit == "edge" else sel["D_per_butterfly"]
        if stub.get("within_margin") != (abs(d) < data["summary"]["margin"]):
            problems.append("within_margin does not follow from the difference")
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
