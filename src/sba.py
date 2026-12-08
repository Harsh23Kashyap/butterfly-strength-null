"""Strength assortativity localization factor r_s (arXiv 2111.12217v1, Section 3.1) on a bursty bipartite stream."""
import numpy as np
from scipy import sparse

DATA = "../../cache/datasets/movielens/ml-100k/u.data"
U_DATA_SHA256 = "06416e597f82b7342361e41163890c81036900f418ad91315590814211dca490"


def load_stream(path=DATA):
    d = np.loadtxt(path, dtype=np.int64)
    order = np.argsort(d[:, 3], kind="stable")
    return d[order]


def burst_ends(stream):
    """Index one past the last record of each burst (unique timestamp)."""
    _, first = np.unique(stream[:, 3], return_index=True)
    return np.append(first[1:], len(stream))


def snapshot_points(n_bursts, n_points=20, start=0):
    step = n_bursts // n_points
    return [start + step * k for k in range(1, n_points + 1)]


def edge_butterflies(users, items):
    """Butterflies through each edge of a simple bipartite graph, and the total."""
    nu, ni = users.max() + 1, items.max() + 1
    a = sparse.csr_matrix((np.ones(len(users), dtype=np.int64), (users, items)), shape=(nu, ni))
    du, di = np.asarray(a.sum(1)).ravel(), np.asarray(a.sum(0)).ravel()
    aata = ((a @ a.T) @ a).toarray()
    b = (aata[users, items] - du[users] - di[items] + 1).astype(float)
    return np.rint(b).astype(np.int64), int(np.rint(b.sum() / 4))


def strengths(users, items, weights):
    su = np.bincount(users, weights=weights)
    si = np.bincount(items, weights=weights)
    return su[users], si[items]


def embedding(delta, weight=None):
    """F1..F4 of Equations 1 to 4; mu and sigma use the same weighting as the probabilities."""
    w = np.ones_like(delta, dtype=float) if weight is None else weight.astype(float)
    w = w / w.sum()
    mu = float(np.sum(w * delta))
    sigma = float(np.sqrt(np.sum(w * (delta - mu) ** 2)))
    f1 = float(w[delta <= mu].sum())
    f2 = float(w[(delta > mu) & (delta <= mu + sigma)].sum())
    f3 = float(w[(delta > mu + sigma) & (delta <= mu + 2 * sigma)].sum())
    f4 = float(w[delta > mu + 2 * sigma].sum())
    return {"F1": f1, "F2": f2, "F3": f3, "F4": f4, "mu": mu, "sigma": sigma, "r_s": f1 - 0.5}


def snapshot_measures(stream, n_edges, null_perms=0, seed=0):
    s = stream[:n_edges]
    users, items, weights = s[:, 0] - 1, s[:, 1] - 1, s[:, 2].astype(float)
    b, total = edge_butterflies(users, items)
    su, si = strengths(users, items, weights)
    keep = b > 0
    su, si, bk = su[keep], si[keep], b[keep]
    delta = np.abs(su - si)
    out = {"edges": int(n_edges), "butterflies": total, "butterfly_edges": int(keep.sum()),
           "edge": embedding(delta), "per_butterfly": embedding(delta, bk)}
    if null_perms:
        rng = np.random.default_rng(seed)
        nulls = {"edge": [], "per_butterfly": []}
        for _ in range(null_perms):
            dn = np.abs(su - rng.permutation(si))
            nulls["edge"].append(embedding(dn)["r_s"])
            nulls["per_butterfly"].append(embedding(dn, bk)["r_s"])
        out["null"] = {k: {"mean": float(np.mean(v)), "sd": float(np.std(v, ddof=1)), "n": null_perms}
                       for k, v in nulls.items()}
    return out
