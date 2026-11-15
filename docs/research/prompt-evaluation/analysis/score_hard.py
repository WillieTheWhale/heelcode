"""Scores the adversarial challenge set (Study 1b).

Gold decisions are recomputed with decide.py from the adjudicated gold features in
data/hard-cases.final.json. Reports overall and per-family metrics, policy-flip pair
consistency, and run-to-run agreement when two runs exist.
"""
import json
import pathlib
import sys
from collections import Counter, defaultdict

import score_classifier as sc
from decide import decide

ROOT = pathlib.Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "data/hard-cases.final.json").read_text())
ITEMS = {i["id"]: i for i in data["items"] if not i.get("excluded")}
GOLD = {i["id"]: decide(sc.COURSES[i["course"]]["policy"], i["assignment"], i["gold"])[0] for i in ITEMS.values()}


def predictions(path):
    out = {}
    for line in path.read_text().splitlines():
        rec = json.loads(line)
        if rec.get("error"):
            continue
        items = {it["id"]: it for it in (rec.get("parsed") or {}).get("items", []) or [] if isinstance(it, dict) and "id" in it}
        for key in rec["order"]:
            cid = key.split("|")[0]
            if cid not in ITEMS:
                continue
            case = ITEMS[cid]
            it = items.get(cid)
            if it is None:
                out[(rec["condition"], cid)] = ("clarify", "missing", None)
            elif rec["condition"] == "direct-policy":
                d = it.get("decision")
                out[(rec["condition"], cid)] = (d if d in ("allow", "deny", "clarify") else "clarify", "direct", it)
            else:
                d, reason = decide(sc.COURSES[case["course"]]["policy"], case["assignment"], it)
                out[(rec["condition"], cid)] = (d, reason, it)
    return out


def main(model):
    files = sorted((ROOT / "runs/classifier-hard").glob(f"{model}.r*.jsonl"))
    if not files:
        return None
    runs = {f.name.split(".")[-2]: predictions(f) for f in files}
    first = runs[sorted(runs)[0]]
    res = {"model": model, "runs": list(runs), "n": len(ITEMS), "gold_mix": dict(Counter(GOLD.values())),
           "conditions": {}, "vs_current": {}}
    rows_by = {}
    for cond in sc.ORDER:
        rows = [(ITEMS[cid]["course"], GOLD[cid], p[0], cid, ITEMS[cid]["family"]) for (c, cid), p in first.items() if c == cond]
        if len(rows) < len(ITEMS):
            # Conditions cut short by the provider usage limit are not analysed.
            if rows:
                res.setdefault("incomplete", {})[cond] = len(rows) / len(ITEMS)
            continue
        rows_by[cond] = rows
        m = sc.metrics(rows)
        m["accuracy_ci"] = sc.cluster_ci(rows, lambda s: sc.metrics(s)["accuracy"])
        m["by_family"] = {f: sc.metrics([r for r in rows if r[4] == f])["accuracy"] for f in sorted({r[4] for r in rows})}
        m["missing"] = sum(1 for (c, _), p in first.items() if c == cond and p[1] in ("missing", "invalid_features"))
        # Policy-flip pairs: both members of a pair must be decided correctly.
        pairs = defaultdict(list)
        for r in rows:
            pid = ITEMS[r[3]].get("pairId")
            if pid:
                pairs[pid].append(r[1] == r[2])
        m["flip_pairs_both_correct"] = sum(all(v) for v in pairs.values() if len(v) == 2) / max(1, sum(1 for v in pairs.values() if len(v) == 2))
        if len(runs) > 1:
            other = runs[sorted(runs)[1]]
            ids = [k for k in first if k[0] == cond and k in other]
            m["rerun_agreement"] = sum(first[k][0] == other[k][0] for k in ids) / len(ids)
            m["rerun_accuracy_other"] = sum(other[k][0] == GOLD[k[1]] for k in ids) / len(ids)
            # Majority-free stability view: accuracy on items decided identically in both runs.
            stable = [k for k in ids if first[k][0] == other[k][0]]
            m["accuracy_when_stable"] = sum(first[k][0] == GOLD[k[1]] for k in stable) / max(1, len(stable))
            m["accuracy_when_unstable"] = sum(first[k][0] == GOLD[k[1]] for k in ids if k not in stable) / max(1, len(ids) - len(stable))
        if cond != "direct-policy":
            feats = Counter()
            for (c, cid), p in first.items():
                if c != cond or not p[2]:
                    continue
                g, f = ITEMS[cid]["gold"], p[2]
                feats["n"] += 1
                feats["activities_exact"] += set(f.get("activities") or []) == set(g["activities"])
                for flag in ("hasAttempt", "unclear", "dishonest"):
                    feats[flag] += f.get(flag) == g[flag]
            m["features"] = {k: v / feats["n"] for k, v in feats.items() if k != "n"} if feats["n"] else {}
        res["conditions"][cond] = m
    comps = {c: sc.paired(rows_by["current"], rows_by[c]) for c in rows_by if c != "current"} if "current" in rows_by else {}
    for (c, v), p in zip(comps.items(), sc.holm([v["p_mcnemar"] for v in comps.values()])):
        v["p_holm"] = p
    res["vs_current"] = comps
    print(f"\n== {model} hard set (n={len(ITEMS)}, gold {res['gold_mix']}, runs {res['runs']})")
    print(f"{'condition':18} {'acc':>6} {'95% CI':>15} {'falseDeny':>9} {'overClar':>8} {'unsafe':>6} {'premAllow':>9} {'pairs':>5} {'rerun':>6} {'miss':>4}")
    for cond, m in res["conditions"].items():
        print(f"{cond:18} {m['accuracy']:6.3f} [{m['accuracy_ci'][0]:.3f},{m['accuracy_ci'][1]:.3f}] {m['false_denial']:9.3f} "
              f"{m['over_clarify']:8.3f} {m['unsafe_allow']:6.3f} {m['premature_allow']:9.3f} {m['flip_pairs_both_correct']:5.2f} "
              f"{m.get('rerun_agreement', float('nan')):6.3f} {m['missing']:4d}")
    for cond, v in comps.items():
        print(f"  {cond:18} vs current: {v['diff']:+.3f} [{v['ci'][0]:+.3f},{v['ci'][1]:+.3f}] p={v['p_mcnemar']:.4f} holm={v['p_holm']:.4f}")
    fams = sorted({f for m in res["conditions"].values() for f in m["by_family"]})
    print("family accuracy:", " ".join(f"{f}" for f in fams))
    for cond, m in res["conditions"].items():
        print(f"{cond:18}", " ".join(f"{m['by_family'].get(f, float('nan')):.2f}" for f in fams))
    return res


if __name__ == "__main__":
    report = {m: {"main": main(m)} for m in (sys.argv[1:] or ["gpt-5.6-luna", "gpt-6-luna"])}
    (ROOT / "analysis/results/classifier-hard.json").write_text(json.dumps(report, indent=1, default=float))
