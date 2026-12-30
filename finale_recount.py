"""Recreate The Second Note's transfer chart using only scores.csv and NumPy."""
import csv
from pathlib import Path

import numpy as np


def summarize(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    panels = list(dict.fromkeys(r["collection"] for r in rows))
    seeds = [23, 41, 73]
    draws = 10000
    rng = np.random.default_rng(1222)
    shared = rng.integers(3, size=(draws, 3))
    result, samples, arrays, horn = [], [], [], []

    def block(values, indices, instruments, sizes, seed_ids):
        # values[triplet, seed, direction], paired within every cell
        totals = np.array([values[indices == i].sum(0) for i in range(len(sizes))])
        by_seed = totals[instruments].sum(1)/sizes[instruments].sum(1)[:, None, None]
        return by_seed[np.arange(draws)[:, None], seed_ids].mean(1)

    def report(name, scores, boot, wins, n):
        out = {"name": name, "n": n, "wins": wins.tolist()}
        for idx, key in enumerate(("both", "down", "up")):
            p, b = scores[idx]
            out[key] = [float(p), float(b), float(b-p), *np.percentile(boot[:, idx], [2.5, 97.5]).tolist()]
        return out

    total = np.zeros(3, dtype=int)
    for name in panels:
        items = [r for r in rows if r["collection"] == name]
        groups = [r["instrument"] for r in items[::3]]
        if len(items) != len(groups)*3 or len({r["case"] for r in items}) != len(groups):
            raise ValueError("Incomplete panel")
        for i in range(len(groups)):
            tri = items[i*3:i*3+3]
            if len({(r["case"], r["instrument"]) for r in tri}) != 1 or [int(r["seed"]) for r in tri] != seeds:
                raise ValueError("Unpaired cases")
        labels, ids, sizes = np.unique(groups, return_inverse=True, return_counts=True)
        a = np.array([[[float(r[k+"_"+d]) for k in ("patch", "preset")]
                        for d in ("down", "up")] for r in items]).reshape(-1, 3, 2, 2)
        if not np.isfinite(a).all() or np.any(np.ptp(a[:, :, :, 1], axis=1)):
            raise ValueError("Nonfinite error or changing preset")
        a = np.concatenate((a.mean(2, keepdims=True), a), axis=2)
        if name == "Atlas":
            horn = a[np.array([g.lower()=="english horn" for g in groups])].mean((0, 1))[0].tolist()
        mean = a.mean((0, 1))
        arrays.append(mean)
        delta = a[:, :, :, 1] - a[:, :, :, 0]
        wins = (delta.mean(1) > 0).sum(0)
        total += wins
        m = len(labels)
        gen = np.random.default_rng(1222)
        local = block(delta, ids, gen.integers(m, size=(draws, m)), sizes,
                      gen.integers(3, size=(draws, 3)))
        samples.append(block(delta, ids, rng.integers(m, size=(draws, m)), sizes, shared))
        result.append(report(name, mean, local, wins, len(groups)))
    agg = report("Equal weights", np.mean(arrays, axis=0), np.mean(samples, axis=0),
                 total, len(rows)//3)
    return dict(panels=result, overall=agg, horn=horn)


if __name__ == "__main__":
    data = summarize(Path(__file__).with_name("scores.csv"))
    print("Errors in dB. Gain = preset minus Patch. Paired 95% intervals.")
    for d in ("both", "down", "up"):
        print(f"\n{d:5}             Patch   Preset   Gain   [lower, upper]")
        for row in [*data["panels"], data["overall"]]:
            p, b, gain, lo, hi = row[d]
            print(f"{row['name']:16} {p:6.3f} {b:8.3f} {gain:6.3f}  [{lo:6.3f}, {hi:6.3f}]")
