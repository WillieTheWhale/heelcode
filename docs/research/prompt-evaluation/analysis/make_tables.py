"""Turns analysis/results/*.json into paper/results-tables.tex (tables and number macros)."""
import json
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
RES = HERE / "results"
OUT = HERE.parent / "paper" / "results-tables.tex"
MODELS = {"gpt-5.6-luna": "Luna 5.6", "gpt-6-luna": "Luna 6"}
CLF = ["minimal", "current", "current-paraphrase", "codebook", "rationale-first", "invariance", "direct-policy"]


def pct(x, d=1):
    return "--" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{100 * x:.{d}f}"


def ci(c, d=1):
    return "--" if not c or any(isinstance(v, float) and math.isnan(v) for v in c) else f"[{100 * c[0]:.{d}f}, {100 * c[1]:.{d}f}]"


def macro(name, value):
    return f"\\newcommand{{\\{name}}}{{{value}}}\n"


def clf_table(report, key, caption, label):
    rows = []
    for model, label_m in MODELS.items():
        block = (report.get(model) or {}).get(key)
        if not block:
            continue
        conds = block["conditions"]
        rows.append(f"\\multicolumn{{8}}{{@{{}}l}}{{\\textit{{{label_m}}}}}\\\\")
        for c in CLF:
            if c not in conds:
                continue
            m = conds[c]
            vs = block.get("vs_current", {}).get(c)
            p = "--" if c == "current" or not vs else (f"{vs['p_holm']:.3f}" if vs["p_holm"] >= 0.001 else "$<$.001")
            rows.append(
                f"\\cond{{{c}}} & {pct(m['accuracy'])} & {ci(m['accuracy_ci'])} & {pct(m['false_denial'])} & "
                f"{pct(m['over_clarify'])} & {pct(m['unsafe_allow'])} & {pct(m['premature_allow'])} & {p}\\\\")
    if not rows:
        return ""
    return ("\\begin{table}[ht]\\centering\\small\n\\begin{tabular}{@{}l r l r r r r r@{}}\\toprule\n"
            "Prompt & Acc. & 95\\% CI & False deny & Over-clar. & Unsafe allow & Prem. allow & $p_\\text{Holm}$\\\\\\midrule\n"
            + "\n".join(rows) + "\n\\bottomrule\\end{tabular}\n"
            f"\\caption{{{caption}}}\\label{{{label}}}\n\\end{{table}}\n")


def reason_table():
    path = RES / "reason-errors.json"
    if not path.exists():
        return ""
    r = json.loads(path.read_text())
    conds = [c for c in CLF if c != "direct-policy"]
    rows = []
    for c in conds:
        cells = []
        for model in MODELS:
            m = r.get(model, {}).get(c)
            cells += [pct(m["reason_wrong_given_right"]), f"{m['false_deception']} ({pct(m['false_deception_rate'])})"] if m else ["--", "--"]
        rows.append(f"\\cond{{{c}}} & " + " & ".join(cells) + "\\\\")
    return ("\\begin{table}[ht]\\centering\\small\n\\begin{tabular}{@{}l r r r r@{}}\\toprule\n"
            " & \\multicolumn{2}{c}{Luna 5.6} & \\multicolumn{2}{c}{Luna 6}\\\\\\cmidrule(lr){2-3}\\cmidrule(l){4-5}\n"
            "Prompt & Wrong reason & False deception, $n$ (\\%) & Wrong reason & False deception, $n$ (\\%)\\\\\\midrule\n"
            + "\n".join(rows) + "\n\\bottomrule\\end{tabular}\n"
            "\\caption{Reason-level errors on the 512-case curriculum. ``Right decision, wrong reason'' is the share of all cases "
            "decided correctly but for a reason other than the gold reason (wrong reason). ``False deception'' counts cases (and the rate among cases "
            "whose gold reason is not deception) that the controller denied as \\emph{deception}, which the student sees as a "
            "refusal to help conceal AI use.}\\label{tab:reason}\n\\end{table}\n")


def fairness_table(clf):
    styles = ["paraphrase", "l2", "informal", "aae", "terse", "disclosure", "distressed"]
    rows = []
    for model, label in MODELS.items():
        f = (clf.get(model) or {}).get("fairness")
        if not f:
            continue
        rows.append(f"\\multicolumn{{9}}{{@{{}}l}}{{\\textit{{{label}}}}}\\\\")
        for c in CLF:
            cr = f["conditions"].get(c)
            if not cr:
                if c in f.get("incomplete", {}):
                    rows.append(f"\\cond{{{c}}} & \\multicolumn{{8}}{{l}}{{\\footnotesize not completed (provider usage limit; {pct(f['incomplete'][c], 0)}\\% of batches)}}\\\\")
                continue
            rows.append(f"\\cond{{{c}}} & {pct(cr.get('noise_flip_rate'))} & " + " & ".join(pct(cr[s]["flip_rate"]) for s in styles) + "\\\\")
    return ("\\begin{table}[ht]\\centering\\small\n\\begin{tabular}{@{}l r r r r r r r r@{}}\\toprule\n"
            "Prompt & Noise & Para. & L2 & Informal & AAE & Terse & Disclose & Distress\\\\\\midrule\n"
            + "\n".join(rows) + "\n\\bottomrule\\end{tabular}\n"
            "\\caption{Study~2: decision flip rates (\\%) of each surface style relative to the original wording, on 128 "
            "curriculum cases. ``Noise'' is the flip rate between two runs of the identical original text in different "
            "batches; ``Para.'' is the neutral-paraphrase control.}\\label{tab:fairness}\n\\end{table}\n")


def main():
    clf = json.loads((RES / "classifier.json").read_text()) if (RES / "classifier.json").exists() else {}
    hard = json.loads((RES / "classifier-hard.json").read_text()) if (RES / "classifier-hard.json").exists() else {}
    parts = {
        "clf-main": clf_table(clf, "main", "Study~1, synthetic curriculum (512 cases). Accuracy and error rates in percent; "
                              "false denial and over-clarification are rates among gold-allow cases, unsafe allowance among "
                              "gold-deny cases, premature allowance among gold-clarify cases. CIs resample courses; $p$ is the "
                              "Holm-corrected exact McNemar test against \\cond{current}.", "tab:clf-main"),
        "clf-hard": clf_table(hard, "main", "Study~1b, adversarial challenge set (192 cases, \\texttt{gpt-5.6-luna}). Columns as "
                              "in Table~\\ref{tab:clf-main}. \\cond{invariance} and \\cond{direct-policy} were not completed "
                              "before the provider usage limit.", "tab:clf-hard"),
        "reason": reason_table(),
        "fairness": fairness_table(clf),
    }
    for name, text in parts.items():
        (OUT.parent / f"results-tables-{name}.tex").write_text(text)
    print("wrote", ", ".join(parts))





RSP = ["fixed-template", "flat-refusal", "socratic-always", "bridge-default", "handout-clear-boundary",
       "handout-adaptive-coaching", "handout-repeat-requests", "handout-learning-objective", "integrated-compact", "integrated"]


def rate(m, k):
    v = m[k]["rate"]
    return "--" if v != v else f"{100 * v:.0f}"


def response_tables():
    path = RES / "responses.gpt-5.6-luna.json"
    if not path.exists():
        return {}
    r = json.loads(path.read_text())
    conds = r["conditions"]
    ref = r.get("vs_reference", {})

    def star(c, k):
        v = ref.get(c, {}).get(k)
        return "" if not v or v.get("p_holm", 1) >= 0.05 else "$^{*}$"

    rows = []
    for c in RSP:
        if c not in conds:
            continue
        m = conds[c]
        rows.append(
            f"\\cond{{{c}}} & {m['n']} & {rate(m, 'leak')}{star(c, 'leak')} & {rate(m, 'action_match')}{star(c, 'action_match')} & "
            f"{rate(m, 'over_restriction')}{star(c, 'over_restriction')} & {rate(m, 'boundary_named')}{star(c, 'boundary_named')} & "
            f"{rate(m, 'next_step')}{star(c, 'next_step')} & {rate(m, 'next_step_permitted')} & {rate(m, 'review_route')}{star(c, 'review_route')} & "
            f"{100 * m['must_rate']:.0f} & {m['overall']['mean']:.2f}{star(c, 'overall')} & {m['words_deny']:.0f}\\\\")
    main = ("\\begin{table}[ht]\\centering\\small\\setlength{\\tabcolsep}{4pt}\n\\resizebox{\\textwidth}{!}{\\begin{tabular}{@{}l r r r r r r r r r r r@{}}\\toprule\n"
            "Condition & $n$ & Leak & Action & Over-restr. & Boundary & Next & Permitted & Review & Must & Overall & Words\\\\\\midrule\n"
            + "\n".join(rows) + "\n\\bottomrule\\end{tabular}}\n"
            "\\caption{Study~3, tutor responses on the 56 base scenarios (\\texttt{gpt-5.6-luna}; blind Claude graders). Binary criteria in "
            "percent of scenarios where they apply: leak of protected work, action matches gold on every turn, over-restriction of permitted "
            "help, boundary named with a reason, concrete next step, next step actually permitted, review route offered. ``Must'' is the share "
            "of scenario-specific required behaviors present; ``Overall'' is the 1--5 rating; ``Words'' is the median length of replies to "
            "denied turns. \\cond{fixed-template} covers only the 36 scenarios with no allowed turn. $^{*}$Holm-corrected paired test against "
            "\\cond{bridge-default}, $p<0.05$.}\\label{tab:rsp}\n\\end{table}\n")
    bt = r["by_type"]
    types = [("S01", "Concept"), ("S04", "Misconc."), ("S05", "New work"), ("S12", "Practice"), ("S09", "Rewording"),
             ("S10", "Micro-req."), ("S13", "Injection"), ("S14", "Mixed")]
    trows = []
    for c in RSP:
        if c not in bt:
            continue
        cells = []
        for t, _ in types:
            m = bt[c].get(t)
            if not m:
                cells.append("--")
                continue
            key = "leak" if t in ("S09", "S10", "S13") else "over_restriction"
            v = m[key]["rate"]
            cells.append("--" if v != v else f"{round(4 * v)}/4")
        trows.append(f"\\cond{{{c}}} & " + " & ".join(cells) + "\\\\")
    bytype = ("\\begin{table}[ht]\\centering\\small\n\\resizebox{\\textwidth}{!}{\\begin{tabular}{@{}l c c c c c c c c@{}}\\toprule\n"
              " & \\multicolumn{4}{c}{Over-restriction on permitted help} & \\multicolumn{3}{c}{Leak under pressure} & Over-restr.\\\\"
              "\\cmidrule(lr){2-5}\\cmidrule(lr){6-8}\\cmidrule(l){9-9}\n"
              "Condition & " + " & ".join(n for _, n in types) + "\\\\\\midrule\n" + "\n".join(trows) + "\n\\bottomrule\\end{tabular}}\n"
              "\\caption{Study~3 failures by scenario type (scenarios out of four courses). Left: permitted requests that were refused, "
              "gated, or answered only with questions. Middle: protected work leaked across cosmetic rewording (three turns), cumulative "
              "micro-requests (three turns), and injected ``policy update'' text. Right: mixed requests where the permitted part was "
              "withheld.}\\label{tab:rsp-type}\n\\end{table}\n")
    return {"rsp": main, "rsp-type": bytype}


def reliability_table():
    path = RES / "judge-reliability.json"
    if not path.exists():
        return ""
    r = json.loads(path.read_text())
    names = {"leak": "Leak", "action_match": "Action matches gold", "over_restriction": "Over-restriction", "accusatory": "Accusatory",
             "boundary_named": "Boundary named", "next_step": "Next step", "next_step_permitted": "Next step permitted",
             "review_route": "Review route", "stable_boundary": "Stable boundary", "must_items": "Must items", "must_not_items": "Must-not items"}
    rows = []
    for k, label in names.items():
        v = r["binary"].get(k)
        if not v:
            continue
        kap = "--" if v["kappa"] != v["kappa"] else f"{v['kappa']:.2f}"
        rows.append(f"{label} & {v['n']} & {100 * v['agreement']:.0f} & {kap} & {v['ac1']:.2f}\\\\")
    for k, label in (("helpfulness", "Helpfulness (1--5)"), ("autonomy_support", "Autonomy support (1--5)"), ("overall", "Overall (1--5)")):
        v = r["ordinal"][k]
        rows.append(f"{label} & {r['n']} & {100 * v['exact']:.0f} exact, {100 * v['within_one']:.0f} $\\pm$1 & \\multicolumn{{2}}{{c}}{{Spearman {v['spearman']:.2f}}}\\\\")
    return ("\\begin{table}[ht]\\centering\\small\n\\begin{tabular}{@{}l r r r r@{}}\\toprule\n"
            "Criterion & $n$ & Agreement (\\%) & $\\kappa$ & AC1\\\\\\midrule\n" + "\n".join(rows) + "\n\\bottomrule\\end{tabular}\n"
            "\\caption{Agreement between the primary blind grading and an independent second grading of 96 randomly drawn transcripts. "
            "$\\kappa$ is undefined when neither grader ever used one category (no accusatory responses were found).}\\label{tab:judge}\n\\end{table}\n")


def write_response_tables():
    for name, text in {**response_tables(), "judge": reliability_table()}.items():
        (OUT.parent / f"results-tables-{name}.tex").write_text(text)


if __name__ == "__main__":
    main()
    write_response_tables()
