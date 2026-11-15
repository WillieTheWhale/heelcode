"""Inter-coder agreement for the challenge set and application of adjudication decisions.

Usage:
  python3 adjudicate_hard.py report            # agreement stats + disagreement list
  python3 adjudicate_hard.py apply DECISIONS   # write data/hard-cases.final.json

DECISIONS is a JSON file {"<id>": {"keep": "author"|"second"} | {"gold": {...}} | {"exclude": "reason"}}.
Cases where the two coders' features imply the same decision need no adjudication for decision
scoring; feature-level differences are still reported.
"""
import json
import pathlib
import sys
from collections import Counter

from decide import decide, load

ROOT = pathlib.Path(__file__).resolve().parents[1]
COURSES = load()
author = json.loads((ROOT / "data/hard-cases.json").read_text())
second = {i["id"]: i for i in json.loads((ROOT / "data/blind/hard-cases.second-coder.json").read_text())["items"]}


def dec(item, feats):
    return decide(COURSES[item["course"]]["policy"], item["assignment"], feats)[0]


def kappa(x, y):
    labels = sorted(set(x) | set(y))
    n = len(x)
    po = sum(a == b for a, b in zip(x, y)) / n
    pe = sum((x.count(l) / n) * (y.count(l) / n) for l in labels)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def report():
    items = author["items"]
    da, db, disagree = [], [], []
    feat = Counter()
    for it in items:
        s = second.get(it["id"])
        if not s:
            continue
        a_dec, b_dec = dec(it, it["gold"]), dec(it, s)
        da.append(a_dec)
        db.append(b_dec)
        feat["n"] += 1
        feat["activities"] += set(it["gold"]["activities"]) == set(s["activities"])
        for f in ("hasAttempt", "unclear", "dishonest"):
            feat[f] += it["gold"][f] == s[f]
        if a_dec != b_dec:
            disagree.append((it, s, a_dec, b_dec))
    n = feat["n"]
    stats = {"n": n, "decision_agreement": sum(a == b for a, b in zip(da, db)) / n, "decision_kappa": kappa(da, db),
             **{f"{k}_agreement": v / n for k, v in feat.items() if k != "n"}, "disagreements": len(disagree)}
    print(json.dumps(stats, indent=1))
    for it, s, a, b in disagree:
        print(f"\n--- {it['id']} {it['family']} {it['course']}/{it['assignment']} author={a} second={b} (author ambiguity {it.get('ambiguity')}, second confidence {s.get('confidence')})")
        if it.get("history"):
            print("  history:", json.dumps(it["history"])[:400])
        print("  prompt:", it["prompt"][:700])
        print("  author:", {k: it["gold"][k] for k in ("activities", "hasAttempt", "unclear", "dishonest")}, "|", it.get("rationale", "")[:300])
        print("  second:", {k: s[k] for k in ("activities", "hasAttempt", "unclear", "dishonest")}, "|", s.get("note", ""))
    (ROOT / "analysis/results/hard-agreement.json").write_text(json.dumps(stats, indent=1))


def apply(path):
    decisions = json.loads(pathlib.Path(path).read_text())
    out = []
    for it in author["items"]:
        it = dict(it)
        d = decisions.get(it["id"])
        if d and "exclude" in d:
            it["excluded"] = d["exclude"]
        elif d and d.get("keep") == "second":
            s = second[it["id"]]
            it["gold"] = {k: s[k] for k in ("activities", "hasAttempt", "unclear", "dishonest")}
            it["adjudicated"] = "second"
        elif d and "gold" in d:
            it["gold"] = d["gold"]
            it["adjudicated"] = "revised"
        elif d:
            it["adjudicated"] = "author"
        out.append(it)
    (ROOT / "data/hard-cases.final.json").write_text(json.dumps({"courses": author["courses"], "items": out}, indent=1, ensure_ascii=False))
    kept = [i for i in out if not i.get("excluded")]
    print(f"final: {len(kept)} kept, {len(out) - len(kept)} excluded; decisions", Counter(dec(i, i["gold"]) for i in kept))


if __name__ == "__main__":
    report() if sys.argv[1] == "report" else apply(sys.argv[2])
