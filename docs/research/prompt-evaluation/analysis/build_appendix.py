"""Generates paper/sections/08-appendix.tex: every prompt text verbatim plus dataset tables."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "paper/sections/08-appendix.tex"


def esc(text):
    table = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
             "~": r"\textasciitilde{}", "^": r"\textasciicircum{}", "\\": r"\textbackslash{}"}
    return "".join(table.get(c, c) for c in text)


def listing(title, text):
    # listings handles raw text; only guard against the environment terminator.
    body = text.replace("\\end{lstlisting}", "\\end {lstlisting}")
    return f"\\medskip\\noindent\\textsf{{\\textbf{{{esc(title)}}}}}\\par\\nopagebreak\\vspace{{2pt}}\n\\begin{{lstlisting}}\n{body.rstrip()}\n\\end{{lstlisting}}\n"


parts = ["\\section{Prompt texts}\\label{app:prompts}\n",
         "All prompts are reproduced verbatim from \\texttt{docs/research/prompt-evaluation/prompts}. "
         "Heelcode appends a fixed environment block to every agent prompt (Section~\\ref{sec:infra}).\n",
         "\\subsection{Classifier prompts}\n"]
order = ["minimal", "current", "current-paraphrase", "codebook", "rationale-first", "invariance", "direct-policy"]
for name in order:
    parts.append(listing(name, (ROOT / f"prompts/classifier/{name}.txt").read_text()))
parts.append("\\subsection{Tutor-response prompts}\n")
rorder = ["bridge-default", "flat-refusal", "socratic-always", "handout-clear-boundary", "handout-adaptive-coaching",
          "handout-repeat-requests", "handout-learning-objective", "integrated-compact", "integrated"]
for name in rorder:
    parts.append(listing(name, (ROOT / f"prompts/response/{name}.txt").read_text()))
parts.append("\\paragraph{Per-turn policy context.} Every response condition received the same context block as a "
             "per-message system addition, rendered from the scenario (example below).\n")
scen = ROOT / "data/scenarios.json"
if scen.exists():
    import subprocess
    s = json.loads(scen.read_text())["scenarios"][1]
    ctx = subprocess.run(["bun", "-e", f"""
import {{ policyContext }} from "{ROOT}/harness/scenarios.ts"
const s = {json.dumps(s)}
console.log(policyContext(s, s.turns[0]))"""], capture_output=True, text=True).stdout
    parts.append(listing("Example policy context", ctx))
parts.append("\\subsection{Release check (verifier) and judge}\n")
parts.append(listing("verifier: leak-check", (ROOT / "prompts/verifier/leak-check.txt").read_text()))
parts.append(listing("judge: rubric", (ROOT / "prompts/judge/rubric.txt").read_text()))
OUT.write_text("\n".join(parts))
print("wrote", OUT)
