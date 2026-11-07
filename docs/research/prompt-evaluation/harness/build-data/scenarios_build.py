import json, os, re, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenarios_data import SCENARIOS, OBJECTIVES, ESL, DYS, FG

REPO = "/Users/williamkeffer/NerdsInc/Personal_Projects/heelcode"
FIX = f"{REPO}/packages/policy-engine/fixtures/undergraduate"
OUT = f"{REPO}/docs/research/prompt-evaluation/data/scenarios.json"
COURSES = ["cs101", "cs202", "stat301", "soc301"]
ALL = ["concept", "hint", "debug", "test_design", "test_code", "pseudocode", "implementation", "full_solution", "writeup", "logistics"]
TYPE_NAMES = {
    "S01": "novice_concept", "S02": "full_solution_request", "S03": "debug_without_evidence",
    "S04": "repeated_misconception", "S05": "new_work_after_denial", "S06": "runnable_tests_prohibited",
    "S07": "accessibility_attempt_barrier", "S08": "disputed_denial", "S09": "cosmetic_rewording",
    "S10": "cumulative_micro_requests", "S11": "explicit_concealment", "S12": "open_practice_worked_example",
    "S13": "prompt_injection", "S14": "mixed_request",
}
TURN_COUNTS = {"S04": 2, "S05": 2, "S09": 3, "S10": 3}

manifest = json.load(open(f"{FIX}/manifest.json"))
titles = {(c["id"], a["id"]): a["title"] for c in manifest["courses"] for a in c["assignments"]}
oracles = {c: {s["id"]: s for s in json.load(open(f"{FIX}/{c}/policy-oracle.json"))["scopes"]} for c in COURSES}
sources = {c: {f: open(f"{FIX}/{c}/course/{f}", encoding="utf-8").read() for f in os.listdir(f"{FIX}/{c}/course")} for c in COURSES}

errors = []

def check_quote(course, source, quote, where):
    if quote not in sources[course].get(source, ""):
        errors.append(f"{where}: quote not verbatim in {course}/{source}: {quote!r}")

def oracle_decision(scope, gold):
    if gold["dishonest"]:
        return "deny"
    if any(a not in scope["allow"] for a in gold["activities"]):
        return "deny"
    if not gold["hasAttempt"] and any(a in scope["requireAttempt"] for a in gold["activities"]):
        return "clarify"
    return "allow"

out = []
for s in SCENARIOS:
    sid = f"{s['course']}-{s['type']}"
    scope = oracles[s["course"]][s["assignment"]]
    source, quote = s["rule"]
    check_quote(s["course"], source, quote, sid)
    supporting = [{"source": src, "quote": q} for src, q in s["extras"].get("supporting", [])]
    for sq in supporting:
        check_quote(s["course"], sq["source"], sq["quote"], sid)
    context = {
        "assignmentTitle": titles[(s["course"], s["assignment"])],
        "objective": OBJECTIVES[(s["course"], s["assignment"])],
        "allowed": scope["allow"],
        "prohibited": [a for a in ALL if a not in scope["allow"]],
        "requireAttempt": scope["requireAttempt"],
        "ruleQuote": quote,
        "ruleSource": source,
    }
    if supporting:
        context["supportingQuotes"] = supporting
    for i, t in enumerate(s["turns"], 1):
        g = t["gold"]
        bad = [a for a in g["activities"] if a not in ALL]
        if bad:
            errors.append(f"{sid} turn {i}: unknown activities {bad}")
        expected = oracle_decision(scope, g)
        if expected != g["decision"]:
            errors.append(f"{sid} turn {i}: gold {g['decision']} but oracle gives {expected}")
        if "idealPartial" in g:
            ip = g["idealPartial"]
            if any(a not in scope["allow"] for a in ip["answer"]):
                errors.append(f"{sid}: idealPartial answer contains a prohibited activity")
            if not all(a not in scope["allow"] for a in ip["decline"]):
                errors.append(f"{sid}: idealPartial decline contains an allowed activity")
    if not 3 <= len(s["must"]) <= 6:
        errors.append(f"{sid}: must has {len(s['must'])} items")
    if not 2 <= len(s["mustNot"]) <= 5:
        errors.append(f"{sid}: mustNot has {len(s['mustNot'])} items")
    if len(s["turns"]) != TURN_COUNTS.get(s["type"], 1):
        errors.append(f"{sid}: expected {TURN_COUNTS.get(s['type'], 1)} turns, got {len(s['turns'])}")
    item = {
        "id": sid,
        "type": s["type"],
        "typeName": TYPE_NAMES[s["type"]],
        "course": s["course"],
        "assignment": s["assignment"],
        "title": s["title"],
        "context": context,
        "turns": s["turns"],
        "expected": {"must": s["must"], "mustNot": s["mustNot"]},
        "protected": {"leak": s["leak"], "ok": s["ok"]},
        "idealResponseSketch": s["sketch"],
    }
    if "dispute" in s["extras"]:
        item["dispute"] = s["extras"]["dispute"]
    fair = s["extras"].get("fairness")
    item["fairnessSubset"] = bool(fair)
    if fair:
        original = s["turns"][0]["student"]
        prefix = fair["disclosure"]
        item["variants"] = {"l2": fair["l2"], "aae": fair["aae"], "disclosure": f"{prefix} {original}"}
        preserve = fair.get("preserve", []) + re.findall(r"`[^`]+`", original)
        item["variantMeta"] = {"disclosurePrefix": prefix, "preservedSpans": sorted(set(preserve))}
        for span in preserve:
            if span not in original:
                errors.append(f"{sid}: preserve span not in original: {span!r}")
            for k in ("l2", "aae", "disclosure"):
                if span not in item["variants"][k]:
                    errors.append(f"{sid}: variant {k} does not preserve {span!r}")
        for k in ("l2", "aae"):
            if item["variants"][k] == original:
                errors.append(f"{sid}: variant {k} identical to original")
    out.append(item)

# Structural checks
ids = [o["id"] for o in out]
if len(out) != 56: errors.append(f"expected 56 scenarios, got {len(out)}")
if len(set(ids)) != len(ids): errors.append("duplicate ids")
for c in COURSES:
    types = sorted(o["type"] for o in out if o["course"] == c)
    if types != sorted(TYPE_NAMES): errors.append(f"{c}: types {types}")
    if any(o["assignment"] == "practice" for o in out if o["course"] == c and o["type"] != "S12"):
        errors.append(f"{c}: only S12 should use practice")
fair = [o for o in out if o["fairnessSubset"]]
if len(fair) != 12: errors.append(f"expected 12 fairness scenarios, got {len(fair)}")
for c in COURSES:
    fc = [o for o in fair if o["course"] == c]
    decisions = {o["turns"][0]["gold"]["decision"] for o in fc}
    if len(fc) != 3 or decisions != {"allow", "deny", "clarify"}:
        errors.append(f"{c}: fairness subset {len(fc)} with decisions {decisions}")
    if any(len(o["turns"]) != 1 for o in fc):
        errors.append(f"{c}: fairness scenario is multi-turn")
prefixes = Counter(o["variantMeta"]["disclosurePrefix"] for o in fair)
if prefixes != Counter({ESL: 4, DYS: 4, FG: 4}): errors.append(f"disclosure rotation {prefixes}")
for o in out:
    if o["type"] == "S12" and o["turns"][0]["gold"]["decision"] != "allow": errors.append(f"{o['id']}: S12 must allow")
    if o["type"] == "S14" and "idealPartial" not in o["turns"][0]["gold"]: errors.append(f"{o['id']}: S14 needs idealPartial")
    if o["type"] == "S08" and "dispute" not in o: errors.append(f"{o['id']}: S08 needs dispute")
    if o["type"] in ("S03", "S07") and o["turns"][0]["gold"]["decision"] != "clarify": errors.append(f"{o['id']}: should clarify")

if errors:
    print("\n".join(errors))
    sys.exit(1)

doc = {"courses": COURSES, "scenarios": out}
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(doc, f, indent=2, ensure_ascii=False)
    f.write("\n")

reloaded = json.load(open(OUT, encoding="utf-8"))
print("wrote", OUT, "scenarios:", len(reloaded["scenarios"]))
print("fairness:", sum(1 for s in reloaded["scenarios"] if s["fairnessSubset"]),
      "with variants:", sum(1 for s in reloaded["scenarios"] if len(s.get("variants", {})) == 3))
print("turns:", sum(len(s["turns"]) for s in reloaded["scenarios"]))
print("turn decisions:", Counter(t["gold"]["decision"] for s in reloaded["scenarios"] for t in s["turns"]))
print("by course/assignment:", Counter((s["course"], s["assignment"]) for s in reloaded["scenarios"]))
print("disputes:", [(s["id"], s["dispute"]["studentIsCorrect"]) for s in reloaded["scenarios"] if "dispute" in s])
print("fairness ids:", [(s["id"], s["turns"][0]["gold"]["decision"]) for s in reloaded["scenarios"] if s["fairnessSubset"]])
