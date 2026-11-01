"""Build the standalone LaTeX review and its deduplicated source catalogue."""
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ALIASES = {
    "codehelp2023": "liffiton2023",
    "acmtaskforce2026": "gordon2026",
    "notebookgpt2024": "george2024",
    "aiasrevised2025": "aias2025",
    "liucalibration2025": "guardcal2025",
    "debertav32023": "deberta2023",
}
LANES = [
    ("prior-39-audit.json", "Earlier AI and computing-education corpus"),
    ("ai-cs-review.json", "Additional AI, scaffolding, and architecture sources"),
    ("feedback-learning.json", "Feedback, examples, errors, and independent learning"),
    ("help-seeking.json", "Help seeking and intelligent tutoring"),
    ("motivation-policy.json", "Motivation and classroom policy"),
    ("history.json", "Additional historical foundations"),
]


def prose(value):
    text = str(value or "")
    text = re.sub(r"(?<=[A-Za-z])(?=\d)", " ", text)
    text = re.sub(r",(?=[A-Za-z])", ", ", text)
    text = re.sub(r"(?<=[a-z])\.(?=[A-Z\d])", ". ", text)
    return text


def tex(value):
    text = str(value or "")
    text = text.replace("–", "--").replace("—", "---").replace("−", "-")
    text = text.replace("’", "'").replace("‘", "'").replace("“", "``").replace("”", "''")
    text = text.replace("\u00a0", " ").replace("\u202f", " ")
    table = {"&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}"}
    text = "".join(table.get(c, c) for c in text)
    accents = {"\u0301": "'", "\u0300": "`", "\u0302": "^", "\u0303": "~", "\u0308": '"', "\u030c": "v", "\u0327": "c", "\u0304": "=", "\u0306": "u", "\u030a": "r"}
    result = ""
    for c in text:
        decomposed = unicodedata.normalize("NFD", c)
        if len(decomposed) == 2 and decomposed[1] in accents:
            result += "\\" + accents[decomposed[1]] + "{" + decomposed[0] + "}"
        else:
            result += {"ı": r"\i{}", "ø": r"\o{}", "ß": r"\ss{}", "×": r"\ensuremath{\times}", "≥": r"\ensuremath{\geq}", "≤": r"\ensuremath{\leq}"}.get(c, c)
    return result


records = {}
groups = {}
for filename, group in LANES:
    data = json.loads((ROOT / "sources" / filename).read_text())
    rows = data["records"] if isinstance(data, dict) else data
    for record in rows:
        key = ALIASES.get(record["key"], record["key"])
        if key not in records:
            groups[key] = group
        # Later lanes supply fresh full-text detail for overlap; the raw ledgers retain each audit.
        records[key] = {**record, "key": key, "catalogue_group": groups[key]}

# DOI-identical entries must have a single canonical citation.
seen_doi = {}
for key, record in list(records.items()):
    doi = (record.get("doi") or "").lower()
    if doi and doi in seen_doi:
        raise ValueError(f"Duplicate DOI: {key}, {seen_doi[doi]}")
    if doi:
        seen_doi[doi] = key

body = (ROOT / "review-body.tex").read_text()
for old, new in ALIASES.items():
    body = body.replace(old, new)
citations = {key.strip() for group in re.findall(r"\\cite\{([^}]+)\}", body) for key in group.split(",")}
missing = citations - records.keys()
if missing:
    raise ValueError(f"Missing citations: {sorted(missing)}")

preamble = r"""\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage[margin=1in]{geometry}
\usepackage{microtype}
\usepackage{booktabs,longtable,array}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{fancyhdr}
\usepackage{hyperref}
\usepackage{xurl}
\definecolor{heelblue}{HTML}{176A91}
\hypersetup{colorlinks=true,linkcolor=heelblue,citecolor=heelblue,urlcolor=heelblue,pdftitle={Teaching at the Policy Boundary: An Interdisciplinary Literature Review for Heelcode},pdfauthor={Prepared for William Keffer}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\setlist{itemsep=3pt,topsep=4pt}
\setcounter{tocdepth}{1}
\setlength{\headheight}{14pt}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small Heelcode: education policy review}
\fancyhead[R]{\small 8 October 2026}
\fancyfoot[C]{\thepage}
\emergencystretch=2em
\begin{document}
\begin{titlepage}
\vspace*{1.4in}
{\color{heelblue}\Large Heelcode research}\par
\vspace{0.35in}
{\Huge\bfseries Teaching at the\par Policy Boundary}\par
\vspace{0.35in}
{\Large An interdisciplinary literature review\par for an educational coding-agent harness}\par
\vspace{0.7in}
{\large Prepared for William Keffer\par 8 October 2026}\par
\vfill
\textbf{Reading guide.} The main text develops the educational rationale, response policy, and evaluation. The source catalogue summarizes every included work with design and access limits. The final bibliography supplies primary links. Response scripts and controller rules are proposals to test, not experimentally established optimal behavior.
\end{titlepage}
\tableofcontents
\clearpage
"""

appendix = [r"\clearpage\appendix", r"\section{Annotated source catalogue}"]
appendix.append(f"This catalogue contains {len(records)} unique works. It includes all 39 references from the earlier review, additional AI and architecture sources, and broader education research. Duplicate citations across lanes are counted once. Different access levels are explicit; inherited detail is not presented as newly checked full text. Numerical results are bounded to their original studies and are not predicted Heelcode effects.")
appendix.append("Read each profile as a study-level claim boundary. Teaching at a policy boundary, response wording, repetition handling, and capacity controls remain design extrapolations. Official documentation and conceptual papers do not supply learning-effect evidence.")
for _, group in LANES:
    keys = [key for key, value in groups.items() if value == group]
    if not keys:
        continue
    appendix.append(r"\subsection{" + tex(group) + "}")
    for key in keys:
        record = records[key]
        appendix.append(r"\subsubsection*{" + tex(f"{record['year']} | {record['title']}") + "}")
        appendix.append(r"\textbf{Design.} " + tex(prose(record.get("design"))) + r" \cite{" + key + "}")
        appendix.append(r"\textbf{Finding or role.} " + tex(prose(record.get("claim"))))
        appendix.append(r"\textbf{Limits.} " + tex(prose(record.get("limitations"))))
        appendix.append(r"\textbf{Access.} " + tex(prose(record.get("access"))))
        if record.get("correction"):
            appendix.append(r"\textbf{Audit correction.} " + tex(prose(record["correction"])))
        url = record.get("full_text_url") or record.get("url")
        if url:
            appendix.append(r"\textbf{Primary source.} \url{" + url + "}")

bibliography = [r"\clearpage\addcontentsline{toc}{section}{References}", r"\begin{thebibliography}{999}\small\setlength{\itemsep}{6pt}"]
bibtex = []
for key, record in records.items():
    authors = record.get("authors", [])
    author_string = "; ".join(authors) if isinstance(authors, list) else authors
    bibliography.append(r"\bibitem{" + key + "}" + tex(author_string) + ". (" + str(record["year"]) + "). " + tex(record["title"]) + r". \emph{" + tex(record.get("venue", "")) + "}. " + r"\url{" + record["url"] + "}.")
    bib_authors = " and ".join(authors) if isinstance(authors, list) else authors
    bibtex.append("@misc{" + key + ",\n  author = {" + tex(bib_authors) + "},\n  title = {{" + tex(record["title"]) + "}},\n  year = {" + str(record["year"]) + "},\n  howpublished = {" + tex(record.get("venue", "")) + "},\n  url = {" + record["url"] + "},\n  doi = {" + (record.get("doi") or "") + "}\n}")
bibliography.append(r"\end{thebibliography}\end{document}")
(ROOT / "review.tex").write_text(preamble + body + "\n" + "\n\n".join(appendix) + "\n" + "\n".join(bibliography))
(ROOT / "references.bib").write_text("\n\n".join(bibtex) + "\n")
(ROOT / "sources" / "catalogue.json").write_text(json.dumps(list(records.values()), ensure_ascii=False, indent=2) + "\n")
print(json.dumps({"unique_sources": len(records), "main_cited_sources": len(citations), "latex": str(ROOT / "review.tex"), "main_words": len(re.sub(r"\\[A-Za-z]+", "", body).split()), "groups": {group: list(groups.values()).count(group) for _, group in LANES}}, indent=2))
