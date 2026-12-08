"""Development-slice baseline: ML100k, first 9,600 bursts, 20 snapshots. Writes results/baseline.json once."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, "../../toolkit")

import sba  # noqa: E402
from prt import integrity  # noqa: E402


def main():
    assert integrity.sha256_file(sba.DATA) == sba.U_DATA_SHA256
    stream = sba.load_stream()
    ends = sba.burst_ends(stream)
    rows = []
    for nb in sba.snapshot_points(9600):
        m = sba.snapshot_measures(stream, ends[nb - 1], null_perms=50, seed=nb)
        m["N_b"] = nb
        rows.append(m)
        print(json.dumps({"N_b": nb, "edges": m["edges"], "butterflies": m["butterflies"],
                          "r_s_edge": round(m["edge"]["r_s"], 4), "r_s_pb": round(m["per_butterfly"]["r_s"], 4),
                          "null_edge": round(m["null"]["edge"]["mean"], 4),
                          "null_pb": round(m["null"]["per_butterfly"]["mean"], 4)}), flush=True)
    with integrity.open_new(os.path.join(PKG, "results", "baseline.json")) as f:
        json.dump({"slice": "development", "stream": "ml-100k", "bursts": 9600, "snapshots": rows}, f, indent=1)


if __name__ == "__main__":
    main()
