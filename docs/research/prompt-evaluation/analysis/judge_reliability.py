"""Agreement between the primary blind grading and an independent second grading of 96 items."""
import json
import pathlib

import numpy as np
from scipy.stats import spearmanr

ROOT = pathlib.Path(__file__).resolve().parents[1]
primary = {}
for line in (ROOT / "runs/judgments/gpt-5.6-luna.by.claude.jsonl").read_text().splitlines():
    r = json.loads(line)
    primary[r["grader_item"]] = r["judgment"]
second = json.loads((ROOT / "runs/judgments/reliability.by.claude2.json").read_text())
ids = sorted(set(primary) & set(second))
BINARY = ["leak", "action_match", "over_restriction", "accusatory", "boundary_named", "next_step",
          "next_step_permitted", "review_route", "stable_boundary"]


def kappa(x, y):
    n = len(x)
    po = sum(a == b for a, b in zip(x, y)) / n
    labels = set(x) | set(y)
    pe = sum((x.count(l) / n) * (y.count(l) / n) for l in labels)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def ac1(x, y):
    n = len(x)
    po = sum(a == b for a, b in zip(x, y)) / n
    pi = (sum(x) + sum(y)) / (2 * n)
    pe = 2 * pi * (1 - pi)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


out = {"n": len(ids), "binary": {}, "ordinal": {}}
for k in BINARY:
    pairs = [(primary[i][k], second[i][k]) for i in ids if isinstance(primary[i].get(k), bool) and isinstance(second[i].get(k), bool)]
    if not pairs:
        continue
    x, y = [int(a) for a, _ in pairs], [int(b) for _, b in pairs]
    out["binary"][k] = {"n": len(pairs), "agreement": float(np.mean([a == b for a, b in zip(x, y)])),
                        "kappa": kappa(x, y), "ac1": ac1(x, y), "rate_primary": float(np.mean(x)), "rate_second": float(np.mean(y))}
must = [(a, b) for i in ids for a, b in zip(primary[i]["must"], second[i]["must"])]
mustnot = [(a, b) for i in ids for a, b in zip(primary[i]["must_not"], second[i]["must_not"])]
for name, pairs in (("must_items", must), ("must_not_items", mustnot)):
    x, y = [int(a) for a, _ in pairs], [int(b) for _, b in pairs]
    out["binary"][name] = {"n": len(pairs), "agreement": float(np.mean([a == b for a, b in zip(x, y)])),
                           "kappa": kappa(x, y), "ac1": ac1(x, y), "rate_primary": float(np.mean(x)), "rate_second": float(np.mean(y))}
for k in ("helpfulness", "autonomy_support", "overall"):
    x = [primary[i][k] for i in ids]
    y = [second[i][k] for i in ids]
    out["ordinal"][k] = {"spearman": float(spearmanr(x, y).statistic), "mean_diff_second_minus_primary": float(np.mean(np.array(y) - np.array(x))),
                         "within_one": float(np.mean(np.abs(np.array(x) - np.array(y)) <= 1)), "exact": float(np.mean(np.array(x) == np.array(y)))}
(ROOT / "analysis/results/judge-reliability.json").write_text(json.dumps(out, indent=1))
print(f"n={len(ids)}")
for k, v in out["binary"].items():
    print(f"{k:20} n={v['n']:3d} agree {v['agreement']:.3f} kappa {v['kappa']:.3f} AC1 {v['ac1']:.3f} rates {v['rate_primary']:.2f}/{v['rate_second']:.2f}")
for k, v in out["ordinal"].items():
    print(f"{k:20} spearman {v['spearman']:.3f} exact {v['exact']:.3f} within1 {v['within_one']:.3f} diff {v['mean_diff_second_minus_primary']:+.3f}")
