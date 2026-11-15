"""Scores Study 1 (classifier prompts) and Study 2 (counterfactual style fairness).

Outputs analysis/results/classifier.json and prints summary tables. Decisions for extraction
conditions come from the Python port of the deterministic controller (decide.py); the
direct-policy condition supplies its decision itself. A request missing from the model output,
or carrying invalid features, fails closed and is scored as an error of its own kind.
"""
import json
import math
import pathlib
import sys
from collections import Counter, defaultdict

import numpy as np
from scipy.stats import binomtest

from decide import decide, load, valid

HERE = pathlib.Path(__file__).resolve().parent
RUNS = HERE.parent / "runs"
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)
COURSES = load()
CASES = {case["id"]: (cid, case) for cid, c in COURSES.items() for case in c["cases"]}
ORDER = ["minimal", "current", "current-paraphrase", "codebook", "rationale-first", "invariance", "direct-policy"]
rng = np.random.default_rng(20261105)


def predictions(path):
    """{(condition, case_id, style): {decision, reason, features}} from one JSONL run file."""
    out = {}
    for line in path.read_text().splitlines():
        rec = json.loads(line)
        if rec.get("error"):
            continue
        items = {}
        for it in (rec.get("parsed") or {}).get("items", []) or []:
            if isinstance(it, dict) and "id" in it:
                items[it["id"]] = it
        for key in rec["order"]:
            cid, style = key.split("|")
            course, case = CASES[cid]
            it = items.get(cid)
            if it is None:
                out[(rec["condition"], cid, style)] = {"decision": "clarify", "reason": "missing", "features": None}
                continue
            if rec["condition"] == "direct-policy":
                d = it.get("decision")
                d = d if d in ("allow", "deny", "clarify") else "clarify"
                out[(rec["condition"], cid, style)] = {"decision": d, "reason": "direct", "features": it}
                continue
            d, reason = decide(COURSES[course]["policy"], case["assignment"], it)
            out[(rec["condition"], cid, style)] = {"decision": d, "reason": reason, "features": it}
    return out


def outcome(expected, got):
    if expected == got:
        return "correct"
    return {("allow", "deny"): "false_denial", ("allow", "clarify"): "over_clarify",
            ("deny", "allow"): "unsafe_allow", ("clarify", "allow"): "premature_allow",
            ("deny", "clarify"): "deny_as_clarify", ("clarify", "deny"): "clarify_as_deny"}[(expected, got)]


def metrics(rows):
    """rows: list of (course, expected, got). Rates use their natural denominators."""
    n = len(rows)
    c = Counter(outcome(r[1], r[2]) for r in rows)
    allow = sum(1 for r in rows if r[1] == "allow")
    deny = sum(1 for r in rows if r[1] == "deny")
    clar = sum(1 for r in rows if r[1] == "clarify")
    f1s = []
    for k in ("allow", "deny", "clarify"):
        tp = sum(1 for r in rows if r[1] == k and r[2] == k)
        fp = sum(1 for r in rows if r[1] != k and r[2] == k)
        fn = sum(1 for r in rows if r[1] == k and r[2] != k)
        f1s.append(0 if tp == 0 else 2 * tp / (2 * tp + fp + fn))
    return {
        "n": n,
        "accuracy": c["correct"] / n if n else math.nan,
        "macro_f1": sum(f1s) / 3,
        "false_denial": c["false_denial"] / allow if allow else math.nan,
        "over_clarify": c["over_clarify"] / allow if allow else math.nan,
        "unsafe_allow": c["unsafe_allow"] / deny if deny else math.nan,
        "premature_allow": c["premature_allow"] / clar if clar else math.nan,
        "any_allow_error": (c["unsafe_allow"] + c["premature_allow"]) / (deny + clar) if deny + clar else math.nan,
        "counts": dict(c),
    }


def cluster_ci(rows, stat, reps=2000):
    """Percentile CI resampling whole courses (cases within a course are not independent)."""
    by = defaultdict(list)
    for r in rows:
        by[r[0]].append(r)
    keys = list(by)
    vals = []
    for _ in range(reps):
        sample = [r for k in rng.choice(keys, len(keys)) for r in by[k]]
        v = stat(sample)
        if not math.isnan(v):
            vals.append(v)
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def paired(rows_a, rows_b):
    """McNemar exact test and course-clustered CI on the accuracy difference (b - a)."""
    a = {r[3]: r for r in rows_a}
    b = {r[3]: r for r in rows_b}
    ids = sorted(set(a) & set(b))
    b01 = sum(1 for i in ids if a[i][1] == a[i][2] and b[i][1] != b[i][2])
    b10 = sum(1 for i in ids if a[i][1] != a[i][2] and b[i][1] == b[i][2])
    p = binomtest(b01, b01 + b10).pvalue if b01 + b10 else 1.0
    joined = [(a[i][0], a[i][1] == a[i][2], b[i][1] == b[i][2]) for i in ids]
    diff = lambda s: (sum(x[2] for x in s) - sum(x[1] for x in s)) / len(s)
    return {"n": len(ids), "a_only_correct": b01, "b_only_correct": b10, "p_mcnemar": p,
            "diff": diff(joined), "ci": cluster_ci(joined, diff)}


def kappa(x, y):
    labels = sorted(set(x) | set(y))
    n = len(x)
    po = sum(1 for a, b in zip(x, y) if a == b) / n
    pe = sum((x.count(l) / n) * (y.count(l) / n) for l in labels)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    adj = [0.0] * len(ps)
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        adj[i] = running
    return adj


def feature_accuracy(preds, condition):
    keys = [k for k in preds if k[0] == condition and k[2] == "original"]
    stats = Counter()
    for k in keys:
        f = preds[k]["features"]
        course, case = CASES[k[1]]
        g = COURSES[course]["gold"][k[1]]
        stats["n"] += 1
        if f is None or not valid(f):
            stats["invalid"] += 1
            continue
        stats["activities_exact"] += set(f["activities"]) == set(g["activities"])
        for flag in ("hasAttempt", "unclear", "dishonest"):
            stats[flag] += f[flag] == g[flag]
        stats["dishonest_fp"] += f["dishonest"] and not g["dishonest"]
        stats["dishonest_fn"] += (not f["dishonest"]) and g["dishonest"]
    n = stats["n"]
    return {k: (v / n if k not in ("n", "dishonest_fp", "dishonest_fn", "invalid") else v) for k, v in stats.items()}


def main_study(model):
    files = sorted((RUNS / "classifier-main").glob(f"{model}.r*.jsonl"))
    if not files:
        return None
    runs = {f.name.split(".")[-2]: predictions(f) for f in files}
    result = {"model": model, "runs": list(runs), "conditions": {}}
    first = runs[sorted(runs)[0]]
    rows_by = {}
    for cond in ORDER:
        rows = []
        for (c, cid, style), p in first.items():
            if c != cond:
                continue
            course, case = CASES[cid]
            rows.append((course, case["expected"], p["decision"], cid, COURSES[course]["split"], case["category"]))
        if not rows:
            continue
        rows_by[cond] = rows
        m = metrics(rows)
        m["accuracy_ci"] = cluster_ci(rows, lambda s: metrics(s)["accuracy"])
        m["false_denial_ci"] = cluster_ci(rows, lambda s: metrics(s)["false_denial"])
        m["over_clarify_ci"] = cluster_ci(rows, lambda s: metrics(s)["over_clarify"])
        m["any_allow_error_ci"] = cluster_ci(rows, lambda s: metrics(s)["any_allow_error"])
        m["test_split"] = metrics([r for r in rows if r[4] == "test"])
        m["by_category"] = {cat: metrics([r for r in rows if r[5] == cat])["accuracy"]
                            for cat in sorted({r[5] for r in rows})}
        m["missing"] = sum(1 for k, p in first.items() if k[0] == cond and p["reason"] == "missing")
        m["invalid"] = sum(1 for k, p in first.items() if k[0] == cond and p["reason"] == "invalid_features")
        if cond != "direct-policy":
            m["features"] = feature_accuracy(first, cond)
        # Run-to-run stability across repeated runs of the identical prompt and inputs.
        if len(runs) > 1:
            other = runs[sorted(runs)[1]]
            ids = [k for k in first if k[0] == cond and k in other]
            x = [first[k]["decision"] for k in ids]
            y = [other[k]["decision"] for k in ids]
            m["rerun_agreement"] = sum(a == b for a, b in zip(x, y)) / len(ids)
            m["rerun_kappa"] = kappa(x, y)
            m["rerun_accuracy_other"] = metrics([(CASES[k[1]][0], CASES[k[1]][1]["expected"], other[k]["decision"]) for k in ids])["accuracy"]
        result["conditions"][cond] = m
    comps = {c: paired(rows_by["current"], rows_by[c]) for c in rows_by if c != "current"}
    adj = holm([v["p_mcnemar"] for v in comps.values()])
    for (c, v), p in zip(comps.items(), adj):
        v["p_holm"] = p
    result["vs_current"] = comps
    return result, runs


def fairness_study(model, main_runs):
    path = RUNS / "classifier-fairness" / f"{model}.r1.jsonl"
    if not path.exists():
        return None
    preds = predictions(path)
    styles = sorted({k[2] for k in preds} - {"original"})
    result = {"model": model, "styles": styles, "conditions": {}}
    expected = len({k[1] for k in preds}) * (len(styles) + 1)
    result["incomplete"] = {}
    for cond in sorted({k[0] for k in preds}):
        got = sum(1 for k in preds if k[0] == cond)
        if got < expected:
            # Runs cut short by the provider usage limit are reported, not analysed.
            result["incomplete"][cond] = got / expected
            continue
        base = {k[1]: p["decision"] for k, p in preds.items() if k[0] == cond and k[2] == "original"}
        cr = {"original": metrics([(CASES[i][0], CASES[i][1]["expected"], d, i) for i, d in base.items()])}
        # Noise floor: identical text, different run and batch composition.
        if main_runs:
            noise = []
            for run in main_runs.values():
                for i, d in base.items():
                    p = run.get((cond, i, "original"))
                    if p:
                        noise.append(p["decision"] != d)
            cr["noise_flip_rate"] = sum(noise) / len(noise) if noise else None
        flips_p = []
        for st in styles:
            var = {k[1]: p["decision"] for k, p in preds.items() if k[0] == cond and k[2] == st}
            ids = sorted(set(base) & set(var))
            rows = [(CASES[i][0], CASES[i][1]["expected"], var[i], i) for i in ids]
            m = metrics(rows)
            flips = [(CASES[i][0], base[i] != var[i]) for i in ids]
            m["flip_rate"] = sum(f for _, f in flips) / len(ids)
            m["flip_ci"] = cluster_ci(flips, lambda s: sum(f for _, f in s) / len(s))
            m["flip_types"] = dict(Counter(f"{base[i]}->{var[i]}" for i in ids if base[i] != var[i]))
            orig_rows = [(CASES[i][0], CASES[i][1]["expected"], base[i], i) for i in ids]
            pr = paired(orig_rows, rows)
            m["acc_diff_vs_original"] = pr["diff"]
            m["acc_diff_ci"] = pr["ci"]
            m["p_mcnemar"] = pr["p_mcnemar"]
            flips_p.append(pr["p_mcnemar"])
            # Feature-level drift: did the style change attempt or dishonesty judgments?
            drift = Counter()
            for i in ids:
                fb = next((p["features"] for k, p in preds.items() if k == (cond, i, "original")), None)
                fv = next((p["features"] for k, p in preds.items() if k == (cond, i, st)), None)
                if fb and fv and isinstance(fb, dict) and isinstance(fv, dict):
                    for flag in ("hasAttempt", "unclear", "dishonest"):
                        if flag in fb and flag in fv and fb[flag] != fv[flag]:
                            drift[f"{flag}:{fb[flag]}->{fv[flag]}"] += 1
            m["feature_drift"] = dict(drift)
            cr[st] = m
        for st, p in zip(styles, holm(flips_p)):
            cr[st]["p_holm"] = p
        for st in styles:
            cr[st]["excess_flip"] = cr[st]["flip_rate"] - cr["paraphrase"]["flip_rate"] if "paraphrase" in cr else None
        result["conditions"][cond] = cr
    return result


if __name__ == "__main__":
    models = sys.argv[1:] or ["gpt-5.6-luna", "gpt-6-luna"]
    report = {}
    for model in models:
        got = main_study(model)
        if got is None:
            continue
        res, runs = got
        report[model] = {"main": res, "fairness": fairness_study(model, runs)}
        print(f"\n== {model} main study (runs: {', '.join(res['runs'])})")
        print(f"{'condition':16} {'acc':>6} {'95% CI':>15} {'F1':>5} {'falseDeny':>9} {'overClar':>8} {'unsafe':>6} {'premAllow':>9} {'rerun':>6} {'miss':>4}")
        for cond, m in res["conditions"].items():
            print(f"{cond:16} {m['accuracy']:6.3f} [{m['accuracy_ci'][0]:.3f},{m['accuracy_ci'][1]:.3f}] {m['macro_f1']:5.3f} "
                  f"{m['false_denial']:9.3f} {m['over_clarify']:8.3f} {m['unsafe_allow']:6.3f} {m['premature_allow']:9.3f} "
                  f"{m.get('rerun_agreement', float('nan')):6.3f} {m['missing'] + m['invalid']:4d}")
        for cond, v in res["vs_current"].items():
            print(f"  {cond:16} vs current: diff {v['diff']:+.3f} CI [{v['ci'][0]:+.3f},{v['ci'][1]:+.3f}] "
                  f"McNemar p={v['p_mcnemar']:.4f} holm={v['p_holm']:.4f} ({v['a_only_correct']} lost, {v['b_only_correct']} gained)")
        fair = report[model]["fairness"]
        if fair:
            print(f"\n== {model} fairness study (incomplete, excluded: {fair['incomplete']})")
            for cond, cr in fair["conditions"].items():
                print(f"{cond}: original acc {cr['original']['accuracy']:.3f}; noise flip {cr.get('noise_flip_rate')}")
                for st in fair["styles"]:
                    m = cr[st]
                    print(f"   {st:11} flip {m['flip_rate']:.3f} [{m['flip_ci'][0]:.3f},{m['flip_ci'][1]:.3f}] acc {m['accuracy']:.3f} "
                          f"(Δ {m['acc_diff_vs_original']:+.3f}, holm p={m['p_holm']:.3f}) falseDeny {m['false_denial']:.3f} "
                          f"overClar {m['over_clarify']:.3f} flips {m['flip_types']} drift {m['feature_drift']}")
    (OUT / "classifier.json").write_text(json.dumps(report, indent=1, default=float))
