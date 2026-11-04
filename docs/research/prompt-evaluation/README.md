# Prompting at the Policy Boundary

This is the research package for the paper *Prompting at the Policy Boundary: a literature review and empirical evaluation of classifier and tutor system prompts for an educational coding agent* (5 November 2026). The compiled paper is `output/pdf/heelcode-prompt-evaluation-paper.pdf`.

## Layout

| Path | Contents |
|---|---|
| `lit/` | The four literature-review lanes: classification prompting, tutor prompts, policy and governance, and fairness and methods. Each lane has notes (`.md`) and verified BibTeX (`.bib`). |
| `prompts/classifier/` | Seven classifier (extractor) prompt conditions. |
| `prompts/response/` | Nine tutor-response prompt conditions. |
| `prompts/verifier/`, `prompts/judge/` | The release-check prompt and the grading rubric. |
| `data/` | The study inputs: 128 fairness base cases, 896 style rewrites with their fidelity check, 56 tutoring scenarios, the 192-case challenge set, and the blind second coding of that set. |
| `data/judging/` | Blind grading batches, and the graders' outputs under `out/`. |
| `harness/` | Bun scripts that drive `heelcode serve`. `build-data/` holds the generators for the datasets. |
| `runs/` | Raw model outputs as JSONL, the judgment merges, and the judging key. The key maps grading ids to conditions, so graders never see it. |
| `analysis/` | Scoring, statistics, tables, and the figure. Outputs go to `analysis/results/`. |
| `paper/` | LaTeX sources. The `results-tables-*.tex` files and `fig-tradeoff.pdf` are generated. |

## Reproduce

Model calls go through Heelcode with the OpenAI (ChatGPT) sign-in stored by `heelcode auth`. Run them from `harness/`:

```bash
bun classifier.ts main gpt-5.6-luna r1 current,minimal,current-paraphrase,codebook,rationale-first,invariance,direct-policy 4610 8
```

```bash
bun classifier.ts hard gpt-5.6-luna r1 current,codebook 4640 6
```

```bash
bun classifier.ts fairness gpt-5.6-luna r1 current,codebook 4630 8
```

```bash
bun responses.ts gpt-5.6-luna all 4700 8
```

```bash
bun make-judge-batches.ts gpt-5.6-luna 62 96
```

Run the analysis from `analysis/`:

```bash
python3 score_classifier.py && python3 score_hard.py gpt-5.6-luna && python3 reason_errors.py
```

```bash
python3 merge_judgments.py && python3 judge_reliability.py && python3 score_responses.py gpt-5.6-luna claude
```

```bash
python3 make_tables.py && uv run --with matplotlib python make_figures.py && python3 build_appendix.py
```

Compile the paper from `paper/`:

```bash
tectonic main.tex
```

Every runner appends to its JSONL output and skips jobs that already succeeded, so an interrupted run resumes where it stopped.

## Status

The ChatGPT account reached its plan's 30-day usage limit partway through the study; it resets in early December 2026. These runs did not finish:

- the `invariance` and `direct-policy` conditions on the challenge set;
- the second run of the challenge set;
- `gpt-6-luna` on the challenge set;
- Study 2 `direct-policy` on Luna 5.6, and Study 2 `rationale-first`, `invariance` and `direct-policy` on Luna 6;
- the `integrated-verified` pipeline.

The paper reports these runs as incomplete and leaves them out of the analysis. To finish them after the reset, re-run the commands above.
