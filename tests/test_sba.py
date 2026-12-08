import os
import sys

import numpy as np
import pytest

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PKG, "src"))
sys.path.insert(0, os.path.join(PKG, "scripts"))

import sba  # noqa: E402


def brute_butterflies(users, items):
    edges = set(zip(users.tolist(), items.tolist()))
    us, its = sorted(set(users.tolist())), sorted(set(items.tolist()))
    n = 0
    for a in range(len(us)):
        for b in range(a + 1, len(us)):
            common = [i for i in its if (us[a], i) in edges and (us[b], i) in edges]
            n += len(common) * (len(common) - 1) // 2
    return n


def test_butterflies_match_brute_force():
    rng = np.random.default_rng(1)
    pairs = {(int(u), int(i)) for u, i in rng.integers(0, 8, size=(40, 2))}
    users = np.array([p[0] for p in pairs])
    items = np.array([p[1] for p in pairs])
    b, total = sba.edge_butterflies(users, items)
    assert total == brute_butterflies(users, items)
    assert b.sum() == 4 * total


def test_complete_k22_has_one_butterfly():
    b, total = sba.edge_butterflies(np.array([0, 0, 1, 1]), np.array([0, 1, 0, 1]))
    assert total == 1 and list(b) == [1, 1, 1, 1]


def test_embedding_sums_to_one_and_rs_range():
    e = sba.embedding(np.array([0.0, 1.0, 2.0, 10.0]))
    assert e["F1"] + e["F2"] + e["F3"] + e["F4"] == pytest.approx(1.0)
    assert -0.5 <= e["r_s"] <= 0.5


def test_snapshot_points():
    assert sba.snapshot_points(9600) == [480 * k for k in range(1, 21)]


def test_runner_refuses_existing_output(tmp_path, monkeypatch):
    import run_extension
    monkeypatch.setattr(run_extension.integrity, "check_seal", lambda pkg: [])
    out = tmp_path / "ext"
    out.mkdir()
    with pytest.raises(FileExistsError):
        run_extension.main(out_dir=str(out))


def test_runner_refuses_broken_seal(monkeypatch, tmp_path):
    import run_extension
    monkeypatch.setattr(run_extension.integrity, "check_seal", lambda pkg: ["changed: PROTOCOL.md"])
    with pytest.raises(SystemExit):
        run_extension.main(out_dir=str(tmp_path / "ext"))
