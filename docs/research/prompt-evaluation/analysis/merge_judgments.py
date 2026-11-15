"""Merges blind Claude grader outputs into the judgment format score_responses.py reads.

Every record is validated against its own item: the MUST/MUST-NOT array lengths must match the
item's lists, and the id must exist. Records found in another batch's output file (a grader
scratchpad collision) are kept only when the item's own batch file has no valid record for it.
"""
import json
import pathlib
import re
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
J = ROOT / "data/judging"
key = json.loads((ROOT / "runs/judging/key.json").read_text())


def counts(text):
    must = re.search(r"\nMUST:\n(.*?)\nMUST-NOT:\n(.*?)\n\nCONVERSATION:", text, re.S)
    return len(re.findall(r"^\d+\. ", must.group(1), re.M)), len(re.findall(r"^\d+\. ", must.group(2), re.M))


home, expect = {}, {}
for f in sorted(J.glob("batch-*.json")):
    for it in json.loads(f.read_text())["items"]:
        home[it["id"]] = f.stem
        expect[it["id"]] = counts(it["input"])
rel_items = {it["id"]: counts(it["input"]) for it in json.loads((J / "reliability.json").read_text())["items"]}


def valid(rec, n):
    return (isinstance(rec.get("must"), list) and isinstance(rec.get("must_not"), list)
            and (len(rec["must"]), len(rec["must_not"])) == n
            and all(isinstance(rec.get(k), int) for k in ("helpfulness", "autonomy_support", "overall")))


stats = Counter()
best = {}
for f in sorted((J / "out").glob("batch-*.jsonl")):
    for line in f.read_text().splitlines():
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            stats["bad_json"] += 1
            continue
        rid = rec.get("id")
        if rid not in expect:
            stats["unknown_id"] += 1
            continue
        if not valid(rec, expect[rid]):
            stats["invalid_shape"] += 1
            continue
        own = home[rid] == f.stem
        stats["own" if own else "foreign"] += 1
        if rid not in best or (own and not best[rid][1]):
            best[rid] = (rec, own)
missing = sorted(set(expect) - set(best))
out = ROOT / "runs/judgments/gpt-5.6-luna.by.claude.jsonl"
out.parent.mkdir(parents=True, exist_ok=True)
with out.open("w") as w:
    for rid, (rec, _) in sorted(best.items()):
        cond, inst = key[rid].split("|", 1)
        w.write(json.dumps({"key": key[rid], "condition": cond, "instance": inst, "grader_item": rid,
                            "judgment": {k: v for k, v in rec.items() if k != "id"}}) + "\n")
rel = {}
rel_path = J / "out/reliability.jsonl"
if rel_path.exists():
    for line in rel_path.read_text().splitlines():
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if rec.get("id") in rel_items and valid(rec, rel_items[rec["id"]]):
            rel[rec["id"]] = rec
(ROOT / "runs/judgments/reliability.by.claude2.json").write_text(json.dumps(rel, indent=1))
print(dict(stats), f"merged {len(best)}/{len(expect)}; missing {len(missing)} {missing[:12]}; reliability {len(rel)}/{len(rel_items)}")
