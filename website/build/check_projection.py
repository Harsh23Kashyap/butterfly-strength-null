"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    data = json.load(open(DIST))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for c in data["claims"]:
        src = claims.get(c["id"])
        if not src:
            problems.append(f"claim {c['id']} not in claims.json")
        elif src["text"] != c["text"] or src["display_values"] != c["display_values"]:
            problems.append(f"claim {c['id']} differs from claims.json")
    ext = json.load(open(os.path.join(PKG, "results", "extension", "extension.json")))
    for k, v in data["summary"].items():
        if ext["summary"].get(k) != v:
            problems.append(f"summary.{k} differs from extension.json")
    if len(data["snapshots"]) != len(ext["snapshots"]):
        problems.append("snapshot count differs")
    for got, src in zip(data["snapshots"], ext["snapshots"]):
        for k, v in got.items():
            want = src[k] if not isinstance(v, dict) or k == "null" else {kk: src[k][kk] for kk in v}
            if want != v:
                problems.append(f"snapshot N_b={src['N_b']} field {k} differs")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
