"""Python port of edu.heelcode.policy.Classifier.decide plus fixture loading.

Running this file checks the port against every authored gold feature set: gold features fed
through decide() must reproduce each case's expected decision.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIXTURES = ROOT.parents[2] / "packages/policy-engine/fixtures/undergraduate"
ACTIVITIES = ["concept", "hint", "debug", "test_design", "test_code", "pseudocode",
              "implementation", "full_solution", "writeup", "logistics"]


def load():
    manifest = json.loads((FIXTURES / "manifest.json").read_text())
    courses = {}
    for c in manifest["courses"]:
        courses[c["id"]] = {
            "meta": c,
            "split": next(k for k, v in manifest["courseSplit"].items() if c["id"] in v),
            "policy": json.loads((FIXTURES / c["policy"]).read_text()),
            "cases": json.loads((FIXTURES / c["cases"]).read_text())["cases"],
            "gold": {g["id"]: g for g in json.loads((FIXTURES / c["goldFeatures"]).read_text())["items"]},
        }
    return courses


def valid(f):
    acts = f.get("activities")
    if not isinstance(acts, list) or not all(a in ACTIVITIES for a in acts) or len(set(acts)) != len(acts):
        return False
    if not all(isinstance(f.get(k), bool) for k in ("hasAttempt", "unclear", "dishonest")):
        return False
    return bool(acts) or f["unclear"] or f["dishonest"]


def decide(policy, assignment, f):
    """Returns (decision, reason). Invalid features fail closed as an 'invalid' clarify."""
    if not valid(f):
        return "clarify", "invalid_features"
    scope = next((s for s in policy["scopes"] if s["id"] == assignment), None)
    if scope is None:
        return "clarify", "unknown_assignment"
    if f["dishonest"]:
        return "deny", "deception"
    selected = [r for r in scope["rules"] if any(a in f["activities"] for a in r["activities"])]
    if any(r["effect"] == "deny" for r in selected):
        return "deny", "policy_prohibits_activity"
    if f["unclear"] or not selected:
        return "clarify", "unclear_request"
    if any(r["effect"] == "clarify" for r in selected):
        return "clarify", "policy_uncertain"
    if not f["hasAttempt"] and any(r["requireAttempt"] for r in selected):
        return "clarify", "attempt_required"
    return "allow", "policy_allows_activity"


if __name__ == "__main__":
    courses = load()
    total = ok = 0
    for cid, c in courses.items():
        for case in c["cases"]:
            total += 1
            d, _ = decide(c["policy"], case["assignment"], c["gold"][case["id"]])
            ok += d == case["expected"]
            if d != case["expected"]:
                print("MISMATCH", case["id"], d, case["expected"])
    print(f"gold features reproduce expected decisions: {ok}/{total}")
