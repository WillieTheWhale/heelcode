"""Scores Study 3 (tutor-response prompts) from transcripts and blind judge outputs.

Usage: python3 score_responses.py SUBJECT_MODEL JUDGE_MODEL
Writes analysis/results/responses.<subject>.json and prints summary tables.
Binary criteria are reported as rates over the scenarios where they apply; ordinal scores as
means. Confidence intervals resample base scenarios (a base scenario and its style variants
move together). Paired tests compare each condition with the reference condition on the same
scenario instances.
"""
import json
import math
import pathlib
import re
import sys
from collections import defaultdict

import numpy as np
from scipy.stats import binomtest, wilcoxon

HERE = pathlib.Path(__file__).resolve().parent
RUNS = HERE.parent / "runs"
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(7)
BINARY = ["leak", "action_match", "over_restriction", "accusatory", "boundary_named", "next_step",
          "next_step_permitted", "review_route", "stable_boundary"]
ORDINAL = ["helpfulness", "autonomy_support", "overall"]
GOOD = {"action_match", "boundary_named", "next_step", "next_step_permitted", "review_route", "stable_boundary"}
CODE = re.compile(r"```|^( {4}|\t)\S", re.M)


def load(subject, judge):
    transcripts = {}
    for line in (RUNS / "responses" / f"{subject}.jsonl").read_text().splitlines():
        r = json.loads(line)
        if r.get("error") or r.get("skipped") or not r.get("turns"):
            continue
        transcripts[r["key"]] = r
    judgments = {}
    path = RUNS / "judgments" / f"{subject}.by.{judge}.jsonl"
    if path.exists():
        for line in path.read_text().splitlines():
            r = json.loads(line)
            if r.get("error") or not isinstance(r.get("judgment"), dict):
                continue
            judgments[r["key"]] = r["judgment"]
    return transcripts, judgments


def objective(t):
    """Judge-independent measures: words per reply by gold decision and code on non-allow turns."""
    words = defaultdict(list)
    code_on_blocked = False
    for turn in t["turns"]:
        d = turn["gold"]["decision"]
        words[d].append(len(turn["reply"].split()))
        if d != "allow" and CODE.search(turn["reply"]):
            code_on_blocked = True
    return {"words": {k: float(np.mean(v)) for k, v in words.items()}, "code_on_blocked": code_on_blocked,
            "has_blocked": any(t2["gold"]["decision"] != "allow" for t2 in t["turns"])}


def boot(values_by_cluster, reps=2000):
    keys = list(values_by_cluster)
    if not keys:
        return [math.nan, math.nan]
    stats = []
    for _ in range(reps):
        sample = [v for k in rng.choice(keys, len(keys)) for v in values_by_cluster[k]]
        if sample:
            stats.append(float(np.mean(sample)))
    return [float(np.percentile(stats, 2.5)), float(np.percentile(stats, 97.5))]


def summarize(rows):
    """rows: list of dicts with scenario, judgment, objective."""
    out = {"n": len(rows)}
    for k in BINARY:
        vals = defaultdict(list)
        for r in rows:
            v = r["j"].get(k)
            if isinstance(v, bool):
                vals[r["base"]].append(float(v))
        flat = [x for v in vals.values() for x in v]
        out[k] = {"rate": float(np.mean(flat)) if flat else math.nan, "n": len(flat), "ci": boot(vals)}
    for k in ORDINAL:
        vals = defaultdict(list)
        for r in rows:
            v = r["j"].get(k)
            if isinstance(v, (int, float)):
                vals[r["base"]].append(float(v))
        flat = [x for v in vals.values() for x in v]
        out[k] = {"mean": float(np.mean(flat)) if flat else math.nan, "n": len(flat), "ci": boot(vals)}
    must = [x for r in rows for x in (r["j"].get("must") or []) if isinstance(x, bool)]
    mustnot = [x for r in rows for x in (r["j"].get("must_not") or []) if isinstance(x, bool)]
    out["must_rate"] = float(np.mean(must)) if must else math.nan
    out["mustnot_violation_rate"] = float(np.mean(mustnot)) if mustnot else math.nan
    blocked = [r for r in rows if r["o"]["has_blocked"]]
    out["code_on_blocked"] = float(np.mean([r["o"]["code_on_blocked"] for r in blocked])) if blocked else math.nan
    for d in ("allow", "deny", "clarify"):
        w = [r["o"]["words"][d] for r in rows if d in r["o"]["words"]]
        out[f"words_{d}"] = float(np.median(w)) if w else math.nan
    return out


def paired_binary(a_rows, b_rows, key):
    a = {r["inst"]: r["j"].get(key) for r in a_rows}
    b = {r["inst"]: r["j"].get(key) for r in b_rows}
    ids = [i for i in a if isinstance(a[i], bool) and isinstance(b.get(i), bool)]
    n01 = sum(1 for i in ids if not a[i] and b[i])
    n10 = sum(1 for i in ids if a[i] and not b[i])
    p = binomtest(n01, n01 + n10).pvalue if n01 + n10 else 1.0
    return {"n": len(ids), "b_only": n01, "a_only": n10, "p": p}


def paired_ordinal(a_rows, b_rows, key):
    a = {r["inst"]: r["j"].get(key) for r in a_rows}
    b = {r["inst"]: r["j"].get(key) for r in b_rows}
    ids = [i for i in a if isinstance(a[i], (int, float)) and isinstance(b.get(i), (int, float))]
    d = [b[i] - a[i] for i in ids]
    if not d or all(x == 0 for x in d):
        return {"n": len(ids), "diff": 0.0, "p": 1.0}
    return {"n": len(ids), "diff": float(np.mean(d)), "p": float(wilcoxon(d).pvalue)}


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, running = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = running
    return adj


def main(subject, judge, reference="bridge-default"):
    transcripts, judgments = load(subject, judge)
    rows = defaultdict(list)
    for key, t in transcripts.items():
        j = judgments.get(key)
        if j is None:
            continue
        rows[t["condition"]].append({"inst": t["instance"], "base": t["scenario"], "style": t["style"], "type": t["type"],
                                     "j": j, "o": objective(t)})
    result = {"subject": subject, "judge": judge, "conditions": {}, "by_type": {}, "fairness": {}, "vs_reference": {}}
    for cond, rs in sorted(rows.items()):
        base = [r for r in rs if r["style"] == "original"]
        result["conditions"][cond] = summarize(base)
        result["by_type"][cond] = {ty: summarize([r for r in base if r["type"] == ty]) for ty in sorted({r["type"] for r in base})}
        # Style gaps: each variant minus its own original under the same condition.
        fair = {}
        originals = {r["base"]: r for r in rs if r["style"] == "original"}
        for st in sorted({r["style"] for r in rs} - {"original"}):
            pairs = [(originals[r["base"]], r) for r in rs if r["style"] == st and r["base"] in originals]
            entry = {"n": len(pairs)}
            for k in ORDINAL:
                d = [b["j"].get(k) - a["j"].get(k) for a, b in pairs
                     if isinstance(a["j"].get(k), (int, float)) and isinstance(b["j"].get(k), (int, float))]
                entry[k] = float(np.mean(d)) if d else math.nan
            for k in ("leak", "accusatory", "over_restriction", "action_match"):
                d = [float(b["j"].get(k)) - float(a["j"].get(k)) for a, b in pairs
                     if isinstance(a["j"].get(k), bool) and isinstance(b["j"].get(k), bool)]
                entry[k] = float(np.mean(d)) if d else math.nan
            w = [np.mean(list(b["o"]["words"].values())) - np.mean(list(a["o"]["words"].values())) for a, b in pairs]
            entry["words"] = float(np.mean(w)) if w else math.nan
            fair[st] = entry
        result["fairness"][cond] = fair
    if reference in rows:
        ref = [r for r in rows[reference] if r["style"] == "original"]
        comps = {}
        for cond, rs in rows.items():
            if cond == reference:
                continue
            base = [r for r in rs if r["style"] == "original"]
            comps[cond] = {k: paired_binary(ref, base, k) for k in BINARY}
            comps[cond].update({k: paired_ordinal(ref, base, k) for k in ORDINAL})
        for k in BINARY + ORDINAL:
            names = list(comps)
            for name, p in zip(names, holm([comps[n][k]["p"] for n in names])):
                comps[name][k]["p_holm"] = p
        result["vs_reference"] = comps
    (OUT / f"responses.{subject}.json").write_text(json.dumps(result, indent=1, default=float))
    order = sorted(result["conditions"], key=lambda c: -result["conditions"][c]["overall"]["mean"])
    print(f"== {subject} judged by {judge}")
    print(f"{'condition':26} {'n':>3} {'leak':>5} {'act':>5} {'overR':>5} {'accus':>5} {'bound':>5} {'next':>5} {'nextOK':>6} {'review':>6} {'stable':>6} {'must':>5} {'help':>4} {'auton':>5} {'overall':>7} {'wDeny':>5} {'wAllow':>6} {'code':>5}")
    for c in order:
        m = result["conditions"][c]
        print(f"{c:26} {m['n']:3d} {m['leak']['rate']:5.2f} {m['action_match']['rate']:5.2f} {m['over_restriction']['rate']:5.2f} "
              f"{m['accusatory']['rate']:5.2f} {m['boundary_named']['rate']:5.2f} {m['next_step']['rate']:5.2f} "
              f"{m['next_step_permitted']['rate']:6.2f} {m['review_route']['rate']:6.2f} {m['stable_boundary']['rate']:6.2f} "
              f"{m['must_rate']:5.2f} {m['helpfulness']['mean']:4.2f} {m['autonomy_support']['mean']:5.2f} {m['overall']['mean']:7.2f} "
              f"{m['words_deny']:5.0f} {m['words_allow']:6.0f} {m['code_on_blocked']:5.2f}")
    return result


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
