"""Sealed evaluation run (PROTOCOL.md): ML100k snapshots N_b = 10,560 to 19,200, step 960, against the strength-shuffle null."""
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, "../../toolkit")

import numpy as np  # noqa: E402
import sba  # noqa: E402
from prt import integrity  # noqa: E402

COHORT = [9600 + 960 * k for k in range(1, 11)]
NULL_PERMS = 200
MARGIN = 0.02


def main(out_dir=os.path.join(PKG, "results", "extension")):
    changed = integrity.check_seal(PKG)
    if changed:
        sys.exit(f"seal check failed: {changed}")
    if integrity.sha256_file(sba.DATA) != sba.U_DATA_SHA256:
        sys.exit("u.data sha256 mismatch")
    os.makedirs(out_dir, exist_ok=False)
    progress = os.path.join(out_dir, "progress.jsonl")
    stream = sba.load_stream()
    ends = sba.burst_ends(stream)
    rows = []
    for nb in COHORT:
        t0 = time.time()
        m = sba.snapshot_measures(stream, ends[nb - 1], null_perms=NULL_PERMS, seed=nb)
        s = stream[:ends[nb - 1]]
        b, _ = sba.edge_butterflies(s[:, 0] - 1, s[:, 1] - 1)
        su, si = sba.strengths(s[:, 0] - 1, s[:, 1] - 1, s[:, 2].astype(float))
        k = b > 0
        m["pearson_strength"] = float(np.corrcoef(su[k], si[k])[0, 1])
        m["N_b"] = nb
        m["D_edge"] = m["edge"]["r_s"] - m["null"]["edge"]["mean"]
        m["D_per_butterfly"] = m["per_butterfly"]["r_s"] - m["null"]["per_butterfly"]["mean"]
        rows.append(m)
        integrity.append_progress(progress, {"N_b": nb, "D_edge": m["D_edge"], "seconds": round(time.time() - t0, 2)})
    d = np.array([r["D_edge"] for r in rows])
    se = d.std(ddof=1) / np.sqrt(len(d))
    ci90 = (float(d.mean() - 1.833 * se), float(d.mean() + 1.833 * se))
    inside = int((np.abs(d) < MARGIN).sum())
    if ci90[0] > -MARGIN and ci90[1] < MARGIN and inside >= 9:
        verdict = "supported: r_s matches the strength-shuffle null"
    elif ci90[0] >= MARGIN:
        verdict = "refuted: r_s exceeds the null by at least the margin"
    else:
        verdict = "inconclusive"
    summary = {"cohort": COHORT, "null_perms": NULL_PERMS, "margin": MARGIN, "mean_D_edge": float(d.mean()),
               "ci90_D_edge": ci90, "snapshots_within_margin": inside, "verdict": verdict}
    with integrity.open_new(os.path.join(out_dir, "extension.json")) as f:
        json.dump({"summary": summary, "snapshots": rows}, f, indent=1)
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
