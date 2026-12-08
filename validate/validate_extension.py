"""Separate validator for results/extension/extension.json.

Written from PROTOCOL.md and arXiv 2111.12217v1 Section 3.1 (Equations 1 to 4) only; it does not import src/ or scripts/.
Usage: python validate_extension.py [extension.json] [out.json]
"""
import copy
import hashlib
import json
import os
import sys

import numpy as np

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# AMENDMENT-1.md: u.data path from ML100K_U_DATA, else the shared cache two levels above the package
DATA = os.environ.get("ML100K_U_DATA") or os.path.normpath(
    os.path.join(PKG, "..", "..", "cache", "datasets", "movielens", "ml-100k", "u.data"))
DATA_SHA = "06416e597f82b7342361e41163890c81036900f418ad91315590814211dca490"
COHORT = [10560 + 960 * k for k in range(10)]
DEV_MAX = 9600
MARGIN = 0.02
T9 = 1.833
NULL_PERMS = 200
NULL_TOL = 0.002
FLOAT_TOL = 1e-9
NULL_SEED_OFFSET = 7_000_003


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_stream():
    raw = np.loadtxt(DATA, dtype=np.int64)
    order = np.argsort(raw[:, 3], kind="stable")
    return raw[order]


def prefix_length(stream, n_bursts):
    ts = stream[:, 3]
    change = np.flatnonzero(np.diff(ts)) + 1
    starts = np.concatenate([[0], change])
    if n_bursts < len(starts):
        return int(starts[n_bursts])
    return len(ts)


def snapshot(stream, n_rows):
    s = stream[:n_rows]
    u_ids, u = np.unique(s[:, 0], return_inverse=True)
    i_ids, i = np.unique(s[:, 1], return_inverse=True)
    a = np.zeros((len(u_ids), len(i_ids)), dtype=np.int64)
    a[u, i] = 1
    co = a @ a.T
    upper = np.triu(co, 1)
    total = int((upper * (upper - 1) // 2).sum())
    du = a.sum(1)
    di = a.sum(0)
    per_edge = (co @ a)[u, i] - du[u] - di[i] + 1
    rating = s[:, 2].astype(float)
    su = np.bincount(u, weights=rating)
    si = np.bincount(i, weights=rating)
    return {"rows": len(s), "distinct_edges": int(a.sum()), "u": u, "i": i, "b": per_edge,
            "total": total, "su": su, "si": si}


def f_embedding(delta, w):
    w = np.asarray(w, dtype=float)
    mu = float(np.sum(w * delta) / w.sum())
    sigma = float(np.sqrt(np.sum(w * (delta - mu) ** 2) / w.sum()))
    bins = [delta <= mu, (delta > mu) & (delta <= mu + sigma),
            (delta > mu + sigma) & (delta <= mu + 2 * sigma), delta > mu + 2 * sigma]
    f = [float(w[m].sum() / w.sum()) for m in bins]
    return {"F1": f[0], "F2": f[1], "F3": f[2], "F4": f[3], "mu": mu, "sigma": sigma, "r_s": f[0] - 0.5}


def recompute(stream, nb):
    snap = snapshot(stream, prefix_length(stream, nb))
    keep = snap["b"] > 0
    su_e = snap["su"][snap["u"][keep]]
    si_e = snap["si"][snap["i"][keep]]
    bk = snap["b"][keep]
    delta = np.abs(su_e - si_e)
    edge = f_embedding(delta, np.ones_like(delta))
    pb = f_embedding(delta, bk)
    rng = np.random.default_rng(nb + NULL_SEED_OFFSET)
    null_e, null_b = [], []
    for _ in range(NULL_PERMS):
        dn = np.abs(su_e - rng.permutation(si_e))
        null_e.append(f_embedding(dn, np.ones_like(dn))["r_s"])
        null_b.append(f_embedding(dn, bk)["r_s"])
    return {"N_b": nb, "edges": snap["rows"], "distinct_edges": snap["distinct_edges"],
            "butterflies": snap["total"], "per_edge_sum": int(snap["b"].sum()),
            "butterfly_edges": int(keep.sum()), "edge": edge, "per_butterfly": pb,
            "pearson_strength": float(np.corrcoef(su_e, si_e)[0, 1]),
            "null_edge_mean": float(np.mean(null_e)), "null_pb_mean": float(np.mean(null_b))}


def verdict_of(d):
    se = d.std(ddof=1) / np.sqrt(len(d))
    lo, hi = d.mean() - T9 * se, d.mean() + T9 * se
    inside = int((np.abs(d) < MARGIN).sum())
    if lo > -MARGIN and hi < MARGIN and inside >= 9:
        v = "supported"
    elif lo >= MARGIN:
        v = "refuted"
    else:
        v = "inconclusive"
    return float(d.mean()), (float(lo), float(hi)), inside, v


def close(a, b, tol=FLOAT_TOL):
    return abs(a - b) <= tol


def check(rec, mine, progress):
    out = []

    def add(name, ok, detail=""):
        out.append({"name": name, "ok": bool(ok), "detail": detail})

    snaps = rec["snapshots"]
    summ = rec["summary"]
    nbs = [s["N_b"] for s in snaps]
    add("cohort order and membership", nbs == COHORT and summ["cohort"] == COHORT, f"{nbs}")
    add("cohort disjoint from development slice", min(nbs) > DEV_MAX and len(set(nbs)) == 10, f"min {min(nbs)}")
    add("null permutations per snapshot", summ["null_perms"] == NULL_PERMS and all(
        s["null"][u]["n"] == NULL_PERMS for s in snaps for u in ("edge", "per_butterfly")))
    if nbs != COHORT:
        return out, {}
    for s in snaps:
        m = mine[s["N_b"]]
        k = s["N_b"]
        add(f"{k} edge count", s["edges"] == m["edges"] == m["distinct_edges"], f"{s['edges']} vs {m['edges']}")
        add(f"{k} butterfly count", s["butterflies"] == m["butterflies"], f"{s['butterflies']} vs {m['butterflies']}")
        add(f"{k} identity sum per-edge = 4 x butterflies", m["per_edge_sum"] == 4 * m["butterflies"])
        add(f"{k} butterfly edges", s["butterfly_edges"] == m["butterfly_edges"])
        for unit in ("edge", "per_butterfly"):
            fs = [s[unit][f"F{j}"] for j in range(1, 5)]
            add(f"{k} {unit} F sums to 1", close(sum(fs), 1.0, 1e-9))
            add(f"{k} {unit} r_s = F1 - 0.5", close(s[unit]["r_s"], s[unit]["F1"] - 0.5))
            bad = [f for f in ("F1", "F2", "F3", "F4", "mu", "sigma", "r_s") if not close(s[unit][f], m[unit][f], 1e-8)]
            add(f"{k} {unit} embedding recomputed", not bad, f"mismatch {bad}" if bad else "")
        add(f"{k} pearson recomputed", close(s["pearson_strength"], m["pearson_strength"], 1e-9))
        add(f"{k} D_edge identity", close(s["D_edge"], s["edge"]["r_s"] - s["null"]["edge"]["mean"]))
        add(f"{k} D_per_butterfly identity",
            close(s["D_per_butterfly"], s["per_butterfly"]["r_s"] - s["null"]["per_butterfly"]["mean"]))
        add(f"{k} independent null mean edge within {NULL_TOL}",
            close(s["null"]["edge"]["mean"], m["null_edge_mean"], NULL_TOL),
            f"{s['null']['edge']['mean']:.5f} vs {m['null_edge_mean']:.5f}")
        add(f"{k} independent null mean per-butterfly within {NULL_TOL}",
            close(s["null"]["per_butterfly"]["mean"], m["null_pb_mean"], NULL_TOL),
            f"{s['null']['per_butterfly']['mean']:.5f} vs {m['null_pb_mean']:.5f}")
    d = np.array([mine[s["N_b"]]["edge"]["r_s"] - s["null"]["edge"]["mean"] for s in snaps])
    mean_d, ci, inside, v = verdict_of(d)
    add("primary mean D recomputed", close(summ["mean_D_edge"], mean_d), f"{mean_d}")
    add("primary 90% interval recomputed", close(summ["ci90_D_edge"][0], ci[0]) and close(summ["ci90_D_edge"][1], ci[1]))
    add("snapshots within margin recomputed", summ["snapshots_within_margin"] == inside, f"{inside} of 10")
    add("verdict label recomputed", summ["verdict"].split(":")[0] == v, f"{v}")
    d_own = np.array([mine[s["N_b"]]["edge"]["r_s"] - mine[s["N_b"]]["null_edge_mean"] for s in snaps])
    _, _, _, v_own = verdict_of(d_own)
    add("verdict with independent null seeds", v_own == v, f"{v_own}")
    add("progress.jsonl matches", [p["N_b"] for p in progress] == nbs and all(
        close(p["D_edge"], s["D_edge"]) for p, s in zip(progress, snaps)))
    return out, {"primary_endpoint": mean_d, "ci90": list(ci), "snapshots_within_margin": inside, "verdict": v,
                 "primary_endpoint_independent_null": float(d_own.mean())}


def corruptions(rec):
    def reorder(r):
        r["snapshots"][0], r["snapshots"][1] = r["snapshots"][1], r["snapshots"][0]

    def score(r):
        r["snapshots"][4]["edge"]["r_s"] += 0.001

    def membership(r):
        r["snapshots"][9]["N_b"] = 20160

    def label(r):
        r["summary"]["verdict"] = "refuted: r_s exceeds the null by at least the margin"

    def count(r):
        r["snapshots"][2]["butterflies"] += 1

    for name, fn in [("swap snapshots 1 and 2", reorder), ("raise one r_s by 0.001", score),
                     ("replace last cohort member", membership), ("flip verdict label", label),
                     ("add one butterfly to a count", count)]:
        c = copy.deepcopy(rec)
        fn(c)
        yield name, c


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(PKG, "results", "extension", "extension.json")
    dst = sys.argv[2] if len(sys.argv) > 2 else os.path.join(PKG, "results", "extension-validation.json")
    prog_path = os.path.join(os.path.dirname(src), "progress.jsonl")
    rec = json.load(open(src))
    progress = [json.loads(line) for line in open(prog_path) if line.strip()]
    data_ok = sha256(DATA) == DATA_SHA
    stream = load_stream()
    mine = {nb: recompute(stream, nb) for nb in COHORT}
    checks, recomputed = check(rec, mine, progress)
    checks.insert(0, {"name": "u.data sha256 matches PROTOCOL.md", "ok": data_ok, "detail": DATA_SHA})
    freeze = json.load(open(os.path.join(PKG, "results", "freeze.json")))
    drift = [p for p, h in freeze["files"].items() if sha256(os.path.join(PKG, p)) != h]
    checks.insert(1, {"name": "sealed files unchanged", "ok": not drift, "detail": f"changed {drift}" if drift else ""})
    tests = []
    for name, c in corruptions(rec):
        res, _ = check(c, mine, progress)
        tests.append({"name": name, "rejected": not all(x["ok"] for x in res)})
    out = {"validator": "validate/validate_extension.py",
           "label": "separately implemented local validation",
           "inputs": {os.path.relpath(src, PKG): sha256(src), os.path.relpath(prog_path, PKG): sha256(prog_path),
                      "u.data (shared cache)": sha256(DATA)},
           "passed": all(x["ok"] for x in checks) and all(t["rejected"] for t in tests),
           "checks_passed": f"{sum(x['ok'] for x in checks)} of {len(checks)}",
           "checks": checks, "corruption_tests": tests, "recomputed": recomputed,
           "notes": f"independent null uses seed N_b + {NULL_SEED_OFFSET}, compared within {NULL_TOL} (PROTOCOL.md rerun tolerance)"}
    with open(dst, "x") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({"passed": out["passed"], "checks": out["checks_passed"], "recomputed": recomputed,
                      "corruption_tests": tests}, indent=1))


if __name__ == "__main__":
    main()
