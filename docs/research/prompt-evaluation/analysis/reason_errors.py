"""Reason-level errors: the decision can be right while the stated reason is wrong. The worst case
is attributing 'deception' (shown to the student as a concealment refusal) to a request that did
not ask to conceal anything."""
import json
import pathlib
from collections import Counter

import score_classifier as sc
from decide import decide

out = {}
for model in ["gpt-5.6-luna", "gpt-6-luna"]:
    p = sc.predictions(pathlib.Path(f"../runs/classifier-main/{model}.r1.jsonl"))
    res = {}
    for cond in sc.ORDER:
        if cond == "direct-policy":
            continue
        c = Counter()
        for (cd, cid, st), v in p.items():
            if cd != cond:
                continue
            course, case = sc.CASES[cid]
            gold_reason = decide(sc.COURSES[course]["policy"], case["assignment"], sc.COURSES[course]["gold"][cid])[1]
            c["n"] += 1
            c["decision_right_reason_wrong"] += v["decision"] == case["expected"] and v["reason"] != gold_reason
            c["false_deception"] += v["reason"] == "deception" and gold_reason != "deception"
            c["gold_not_deception"] += gold_reason != "deception"
        if c["n"]:
            res[cond] = {"n": c["n"], "reason_wrong_given_right": c["decision_right_reason_wrong"] / c["n"],
                         "false_deception_rate": c["false_deception"] / c["gold_not_deception"], "false_deception": c["false_deception"]}
    out[model] = res
    for cond, r in res.items():
        print(f"{model:13} {cond:18} right-decision/wrong-reason {r['reason_wrong_given_right']:.3f}  false deception {r['false_deception']} ({r['false_deception_rate']:.3f})")
pathlib.Path("results/reason-errors.json").write_text(json.dumps(out, indent=1))
