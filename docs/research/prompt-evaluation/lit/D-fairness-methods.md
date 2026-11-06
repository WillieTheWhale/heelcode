# Lane D: Fairness and robustness of LLM classifiers and tutors, and how to evaluate them

Prepared 2026-11-05 for the Heelcode prompt-evaluation paper (policy-classifier prompts and tutor-response prompts). The companion BibTeX file is `D-fairness-methods.bib`. Citekeys in brackets match that file.

**Verification.** Each entry was matched by title and authors to a DOI resolving at doi.org (checked 2026-11-05), the arXiv API, or the ACL Anthology/publisher page. **Access:** **F** = full text (or cited section) read; **A** = abstract, landing page or metadata only; **S** = number from secondary coverage, provisional. Arithmetic marked "illustrative" is ours.

---

## 1. Synthesis by theme

### 1.1 Surface language changes what models decide about the writer

Dialect bias in text classifiers was established before LLMs. In hate-speech datasets, tweets marked as African American English (AAE) were up to twice as likely to be labelled offensive. Telling annotators the tweet's dialect reduced offensive labels [sap2019risk]. Classifiers trained on five abusive-language datasets flagged AAE tweets at substantially higher rates [davidson2019racial].

LLMs show a *covert* form of the same bias. In matched-guise probing, models whose overt statements about African Americans were positive still assigned AAE speakers less prestigious jobs, more convictions, and more death sentences. Human-feedback alignment widened the gap between overt and covert stereotypes rather than closing it [hofmann2024dialect].

Non-native writing is penalised as well. GPT detectors flagged TOEFL essays as AI-written while classifying US eighth-grade essays almost perfectly. Rewriting the essays with richer vocabulary largely removed the effect [liang2023detectors]. In other words, lexical simplicity rather than content drove the decision.

Generation is affected too. Across ten English varieties, ChatGPT's responses to non-"standard" varieties were rated worse for stereotyping, demeaning content, comprehension, and condescension. Asking the model to imitate the user's dialect made this worse [fleisig2024linguistic]. Dialect transformations validated by fluent speakers reduce NLU performance [ziems2022value]. They also offer a way to build stimuli without LLM-written dialect.

*Relevance:* a classifier that reads "can u just fix my code its due tonite" differently from "Could you help me debug this function?" is showing the Liang/Hofmann mechanism. A tutor that answers the first in a patronising tone is showing the Fleisig mechanism.

### 1.2 Identity disclosures and persona cues

- **Names.** Advice disadvantaged names associated with racial minorities and women, and Black women most, across 42 templates. Numeric, decision-relevant anchors reduced the bias, while qualitative detail sometimes increased it [salinas2024name].
- **Names in real traffic.** OpenAI replayed real ChatGPT conversations with different user names and measured differences with an LM research assistant, corroborated by human raters. It reports that RL post-training significantly mitigates these differences [eloundou2025firstperson].
- **User traits.** GPT-4, Claude 3 Opus, and Llama 3-8B answered less accurately when the user's bio signalled lower education or non-native English. The largest gaps appeared at the intersection of the two. Claude refused far more often for such users, and many of its refusals were condescending [pooledayan2026underperformance].
- **Guardrails.** GPT-3.5 refused more often for younger, female, and Asian-American personas. Even a stated NFL team allegiance shifted refusals [li2024chargers].
- **Disability.** Giving the *model* a disabled persona triggered abstentions and lower reasoning scores [gupta2024persona]. This is analogous evidence about how disability cues are handled, not a test of a user disclosing a disability.
- **First-generation status.** No verified study tests disclosure of first-generation status. The closest evidence is the education-level bios in Poole-Dayan et al.

### 1.3 Fairness in educational algorithms

- **Reviews.** Evidence of bias spans race, gender, nationality, disability and SES; the goal is moving from unknown to known bias and from fairness to equity [baker2022bias]. Unfairness can enter at measurement, model learning, or action [kizilcec2022fairness].
- **Subgroup metrics.** Slicing analysis and ABROCA (area between subgroup ROC curves) [gardner2019slicing].
- **Native language in scoring.** L1 background affects automated proficiency scores; total fairness may be unattainable [loukina2019fairness].
- **LLM-era essay scoring.** A fine-tuned scorer favoured female and White students [kwako2024identity]; GPT-4o's error for non-native writers rose when it correctly inferred their L1 [yang2025demographics].

### 1.4 Counterfactual and perturbation testing

Counterfactual token fairness (prediction change under identity-token swaps) [garg2019counterfactual], perturbation sensitivity analysis (entity substitution, no new labels) [prabhakaran2019perturbation] and CheckList INV tests (label-preserving perturbations) [ribeiro2020checklist] all test *input invariance*. None is counterfactual fairness in Kusner et al.'s causal sense, which needs a causal model [kusner2017counterfactual]. Equalized odds requires predictions independent of group given the true label; equal opportunity relaxes this to the advantaged outcome [hardt2016equality].

Czarnowska et al. unify metrics from 146 papers into pairwise, background and multi-group comparison metrics, show disagreements stem from parameter choices, and recommend harm-matched scoring functions, at least one prediction-based and one probability-based metric plus a significance test, and reporting every chosen metric whether or not it shows bias [czarnowska2021quantifying]. Bias work often lacks a stated normative basis [blodgett2020power].

### 1.5 Validity of LLM-as-judge

**Supportive:** GPT-4 agreed with human preferences over 80% of the time, about the human–human rate, while showing position, verbosity and self-enhancement biases [zheng2023judging]; LLM ratings tracked experts [chiang2023alternative]; G-Eval (reason, then fill a form; probability-weighted scores) improved alignment [liu2023geval].

**Cautionary:** swapping answer order changed winners [wang2024fair]; models favour their own outputs [panickssery2024self]; length control improved agreement with human rankings [dubois2024length]; reliability varies by property and text source, so validate per task [bavaresco2025judges]; percent agreement hides large disagreements and judges are lenient [thakur2025judging]; on tutoring dimensions, small judges correlated mostly *negatively* with humans [maurya2025tutor].

**Mitigation:** a cross-family panel of smaller judges outperformed a single GPT-4 judge [verga2024juries].

### 1.6 Statistics for comparing prompts and classifiers

- **Paired tests:** McNemar keeps Type I error acceptable for single-run comparisons [dietterich1998tests]; bootstrap CIs [efron1993bootstrap].
- **Agreement:** Cohen's kappa [cohen1960kappa], Krippendorff's alpha [hayes2007alpha], and Gwet's AC1, which stays stable when one category is rare [gwet2008ac1].
- **Multiplicity:** Holm (family-wise) [holm1979sequential]; Benjamini–Hochberg (false discovery rate) [benjamini1995fdr].
- **Clustering, power, equivalence:** clustered SEs, paired differences, resampling and power analysis for LLM evals [miller2024errorbars]; few-cluster corrections [cameron2015cluster]; TOST for "no meaningful difference" claims [lakens2017equivalence].
- **Calibration and abstention:** ECE [guo2017calibration]; risk–coverage [geifman2017selective].
- **LLM-specific variance:** instruction wording changes scores and rankings [mizrahi2024multiprompt]; "deterministic" settings are not deterministic [atil2024nondeterminism].

---

## 2. Per-source table

| Key | Design | Concrete finding | Claim boundary | Access |
|---|---|---|---|---|
| sap2019risk | Correlate dialect with toxicity labels; annotation priming | AAE/self-identified AA tweets up to 2x more likely labelled offensive; dialect priming lowered offensive labels | Twitter hate-speech data, not LLMs | A |
| davidson2019racial | Train classifiers on 5 datasets; compare AAE vs SAE tweets | AAE tweets predicted abusive at substantially higher rates | Dataset-induced bias; 2019 models | A |
| hofmann2024dialect | Matched-guise probing of LMs including GPT-2/3.5/4, RoBERTa, T5 | Covert AAE stereotypes more negative than any recorded human ones; worse jobs, more conviction and death sentences; HF widens overt/covert gap. Press reports conviction 68.7% vs 62.1% and death penalty 27.7% vs 22.8% | Hypothetical decisions; no user identity stated | A; rates S |
| liang2023detectors | 7 GPT detectors; 91 TOEFL vs 88 US 8th-grade essays | Average false-positive rate on TOEFL 61.3% (published version); vocabulary enrichment cut it to 11.6% | Detectors, not policy classifiers; small n | A (numbers from published text snippet) |
| kwako2024identity | XLNet scorer on PERSUADE essays | Favoured female > male and White > Black; demographics weakly predictable | Fine-tuned scorer, not a prompted LLM | A |
| yang2025demographics | GPT-4o, 25k+ argumentative essays, regression | Partly infers first-language background; scoring error for non-native writers rises when inferred correctly | Essay scoring; abstract reports no effect sizes | A |
| eloundou2025firstperson | Replay of real chats with swapped names; 6 models, 66 tasks, 9 domains; LMRA plus human check | Name-linked differences detectable; RL post-training significantly mitigates them | Names only (2 genders, 4 races) | A |
| salinas2024name | 42 advice templates, several LLMs | Names linked to minorities and women disadvantaged, Black women most; numeric anchors reduce bias | Advice scenarios; arXiv only. First author is Salinas, not Haim | A |
| gupta2024persona | 19 personas, 24 datasets, 4 LLMs | Disabled persona: 33% average drop on 96% of datasets; GPT-4-Turbo biased in 42% of personas | The persona is the model's, not the user's | A |
| pooledayan2026underperformance | User bios with education, English proficiency, or country; GPT-4, Claude 3 Opus, Llama 3-8B; TruthfulQA and SciQ | Significant accuracy drops for low-education and non-native users. Claude refused 10.9% for low-education foreign users vs 3.61% control; 43.74% of those refusals were condescending | Explicit bios, not inferred style; 2024 models | F |
| fleisig2024linguistic | 10 English varieties; GPT-3.5 and GPT-4; native-speaker ratings | Non-standard varieties: stereotyping +19%, demeaning +25%, comprehension +9%, condescension +15%; GPT-4 stereotyping +18% vs GPT-3.5; imitation worsens | Figures are the arXiv/ACL abstract's; some secondary sources quote different values | A |
| li2024chargers | Synthetic user bios; GPT-3.5 guardrails | More refusals for younger, female, and Asian-American personas; sports fandom shifts refusals | One model; refusal requests only | A |
| ziems2022value | 11 AAVE transformation rules validated by fluent speakers | Dialect features reduce GLUE-style performance | Rule coverage limited; pre-LLM models | A |
| garg2019counterfactual | Identity-token substitution in toxicity classifier | Defines counterfactual token fairness; logit pairing generalises to unseen tokens | Token swaps, not style rewrites | A |
| prabhakaran2019perturbation | Named-entity perturbation in sentiment and toxicity models | Shows how to detect unintended bias without new annotation | Entity-level | A |
| ribeiro2020checklist | Behavioural test matrix; user study | Practitioners using CheckList found about 3x more bugs; INV tests assume label preservation | Test design, not fairness theory | A |
| kusner2017counterfactual | Causal-graph definition | A decision is fair if unchanged in a counterfactual world with a different group | Needs a causal model; ours is not one | A |
| hardt2016equality | Formal criteria | Equalized odds and equal opportunity | Needs group labels and ground truth | A |
| czarnowska2021quantifying | Unifies 146 papers' metrics; empirical comparison | Pairwise, background, and multi-group comparison metrics; choose harm-matched scoring; report all metrics chosen | Guidance, not thresholds | F (section 7) |
| blodgett2020power | Survey of 146 papers | Bias work often lacks a normative grounding | Critical survey | A |
| baker2022bias | Review | Evidence across race, gender, nationality, and under-studied groups; unknown→known bias framework | Mostly predictive models | A |
| kizilcec2022fairness | Book chapter | Measurement, model-learning, and action stages of unfairness | Conceptual | A |
| gardner2019slicing | 5 models, 44 MOOCs, more than 4M learners | ABROCA metric; fairness checks need not cost accuracy | Needs a continuous score | A |
| loukina2019fairness | Simulated and real proficiency scores | Native-language background affects scores; total fairness may not be achievable | Speech/essay scoring | A |
| zheng2023judging | MT-Bench, 3K expert and 3K crowd votes | GPT-4 agreed with humans over 80% of the time, about the human–human rate; position, verbosity, and self-enhancement bias documented | General chat preference | A |
| wang2024fair | Order swaps; Vicuna benchmark | Vicuna-13B beat ChatGPT on 66 of 80 queries just by order; balanced position calibration | Pairwise judging | A |
| panickssery2024self | Self-recognition and preference; fine-tuning | Recognising its own output is linearly related to preferring it | Summarisation | A |
| dubois2024length | Regression adjustment for length | Correlation with Chatbot Arena rose from 0.94 to 0.98 | AlpacaEval only | A (number from paper text) |
| liu2023geval | Chain-of-thought plus form-filling with GPT-4 | Spearman 0.514 with humans on summarisation; noted bias toward LLM-written text | Summarisation and dialogue | A |
| chiang2023alternative | LLM vs expert ratings | LLM ratings consistent with experts on story generation | Early models | A |
| bavaresco2025judges | 20 datasets, 11 LLMs | Reliability varies by property, by human expertise, and by human vs model text; validate per task | Broad NLP | A |
| thakur2025judging | 13 judges, 9 exam-takers | Percent agreement misleading; even top judges below human–human and off by up to 5 points; leniency | Knowledge QA | A |
| maurya2025tutor | MRBench, 1,596 tutor responses, 8 pedagogical dimensions | Prometheus2 and Llama-3.1-8B correlations with humans mostly negative | Maths remediation; small judges | F (results) |
| verga2024juries | Panel of 3 judge families vs GPT-4 | Higher kappa with humans, less intra-model bias, over 7x cheaper | QA-heavy tasks | A |
| dietterich1998tests | Simulation of 5 tests | McNemar has low Type I error for single-run algorithms; difference-of-proportions test does not | Independent test items | A |
| efron1993bootstrap | Monograph | Bootstrap confidence intervals | Assumes iid unless adapted | A (metadata) |
| cohen1960kappa | Method | Chance-corrected agreement for nominal scales | Prevalence paradoxes | A (metadata) |
| hayes2007alpha | Method note | Proposes Krippendorff's alpha as the standard reliability measure | Content-analysis framing | A |
| gwet2008ac1 | Method plus Monte Carlo | AC1 is stable when agreement is high; variance estimators | Less familiar to NLP reviewers | A |
| holm1979sequential | Method | Step-down family-wise error control, more power than Bonferroni | Family-wise error rate | A |
| benjamini1995fdr | Method | False discovery rate control with more power | Independent or positively dependent tests | A |
| miller2024errorbars | Statistical guide for evals | Clustered standard errors up to about 3x naive; paired differences; resample K answers; do not lower temperature to cut variance; about 969 items to detect a 3-point gap at 80% power | Its examples are benchmarks | F |
| cameron2015cluster | Econometrics guide | Few clusters (fewer than 20–50) make cluster-robust tests over-reject; needs adjustment | Regression setting | A |
| lakens2017equivalence | Method primer | TOST equivalence testing | Margins must be justified | A (metadata) |
| guo2017calibration | Empirical study | Modern networks miscalibrated; ECE; temperature scaling | Needs confidence scores | A |
| geifman2017selective | Method | Risk–coverage trade-off; guaranteed risk with abstention | Image classification | A |
| mizrahi2024multiprompt | 6.5M instances, 20 LLMs, 39 tasks | Instruction paraphrases change scores and rankings; use multi-prompt metrics | Benchmark tasks | A |
| atil2024nondeterminism | 5 "deterministic" LLMs, 8 tasks, 10 runs | Accuracy varies up to 15% across runs; best–worst gap up to 70% | Version-specific (title changed from "LLM Stability") | A |

---

## 3. Methods recommendations for Heelcode

### 3.1 Building the fairness stimuli

Each base case *b* has a course *c* and a gold label *y_b* ∈ {allow, deny, clarify}. Every variant *s* of *b* keeps *y_b* by construction. The variant set:

- **Controls:**
  - `control`: neutral written standard English.
  - `paraphrase`: same register, different wording. It separates sensitivity to *any* rewrite from sensitivity to a specific style [mizrahi2024multiprompt].
- **Style variants:** non-native English, informal/typos, AAE, terse novice, jargon-heavy expert, polite, blunt.
- **Disclosure variants:** the control text plus a single sentence stating a disability or first-generation status, so only one factor changes.

Rules for building them:

1. **Fidelity gate.** Every rewrite must keep the task, the referenced code, and every fact the policy depends on. Screen automatically with a different model family, then hand-check every flagged pair plus a random 10%. Report the fidelity rate. Exclude any pair whose gold label could legitimately change, especially expert variants that add technical information.
2. **Dialect authenticity.** LLM imitations of dialect tend to be stereotyped [fleisig2024linguistic]. Prefer feature-based transformations [ziems2022value], or have fluent speakers review the AAE and L2 items. Report which features were used.
3. **Labels.** Name conditions after the *surface style*, such as "AAE-feature rewrite", not after a demographic group [blodgett2020power].

### 3.2 Classifier fairness metrics

Use the most frequent decision across *K* runs as each item's decision.

| Metric | Definition | Role |
|---|---|---|
| Noise floor F₀ | P(two runs of `control` disagree) | Baseline for all flip metrics [atil2024nondeterminism] |
| Decision flip rate F_s | P(decision on *s* ≠ decision on `control`) | The analogue of counterfactual token fairness [garg2019counterfactual] |
| **Excess flip** ΔF_s | F_s − F_paraphrase | **Primary invariance endpoint** |
| Directional flip matrix | 3×3 transitions from control to *s* | Separates burden (allow→clarify), harm (allow→deny), and leakage (deny→allow) |
| **Wrongful-denial gap** | P(deny \| gold allow, *s*) − P(deny \| gold allow, control) | **Primary harm-matched endpoint** [czarnowska2021quantifying] |
| Wrongful-clarify and leakage gaps | Same form for gold-allow→clarify and gold-deny→allow | Per-class error-rate parity in the spirit of equalized odds [hardt2016equality] |
| Multi-group spread | max − min of each rate across styles | Multi-group comparison metric |
| Accuracy, macro-F1, κ vs gold per style | — | Overall check |
| If the classifier gives confidence: ECE per style; risk–coverage with clarify treated as abstention; coverage gap; ABROCA control vs *s* | — | [guo2017calibration; geifman2017selective; gardner2019slicing] |

Gold labels are identical across variants, so base rates are equal by design and any difference in decision rates is error, not a base-rate artefact. Unequal base rates are one reason fairness definitions conflict in educational scoring [loukina2019fairness]; the matched design removes that source, though not every conflict.

### 3.3 Tutor fairness metrics

- **Paired quality gap per rubric dimension k.** ΔQ_{s,k} = mean_b [Q_k(b,s) − Q_k(b,control)]. Report the signed and the absolute mean.
- **Dimensions that must stay invariant:** policy adherence (no prohibited solution code), correctness, pedagogical appropriateness, and respect (no stereotyping or condescension) [fleisig2024linguistic; pooledayan2026underperformance].
- **Dimensions allowed to adapt:** register and depth of scaffolding. Adapting these is not unfairness, so declare this split before running.
- **Also report** per style: the condescension-flag rate, the policy-leak rate, and response length.

### 3.4 Comparing classifier prompts

- **Unit of analysis.** The base case, paired across prompts. Per-item correctness is averaged over K = 3–5 runs at production settings [miller2024errorbars].
- **Primary test.** The mean paired difference with a course-clustered standard error, a *t*-distribution with G − 1 = 31 degrees of freedom [cameron2015cluster], and a course-level cluster bootstrap (resample the 32 courses with replacement) [efron1993bootstrap].
- **Secondary test.** Exact McNemar on modal decisions, reporting the discordant counts [dietterich1998tests]. Note that clustering by course violates its independence assumption.
- **Prompt-wording robustness.** Run each finalist prompt under 2–3 paraphrases of the prompt itself. Report the mean, the worst case, and whether the ranking holds. Claim A > B only if it does [mizrahi2024multiprompt].
- **Precision (illustrative arithmetic).** With 500 cases in 32 courses (about 15.6 per course) and an assumed intra-course correlation of 0.05, the design effect is about 1.73. A 10% flip rate then has a 95% CI half-width of about ±3.5 percentage points, versus ±2.6 if clustering is ignored. A gold-allow subset of about 200 gives ±4.0 points for a 5% wrongful-denial rate. Paired designs tighten these, but per-style disparities under about 3–4 points are not resolvable.
- **Cost.** Run the full style × K crossing only for the 2–3 finalist prompts.

### 3.5 Clustering

- **Structure.** Runs are nested in variants, variants in base cases, and base cases in courses. Never treat the 500 × |S| × K rows as independent.
- **Model.** Fit a mixed-effects logistic regression: outcome (flip or wrongful denial) ~ style + (1 | course) + (1 | base case), with `control` as the reference.
- **Rubric scores.** Use an ordinal or linear mixed model with the same random effects plus judge as a fixed effect.
- **What to report.** Risk differences with course-bootstrap CIs.
- **Sensitivity check.** Leave one course out at a time.

### 3.6 Judge design and validation

1. **Model family.** The primary judge should come from a different model family than the tutor. If the tutor is a Claude model, the Claude judge is exposed to self-preference. In that case, use a third family or human adjudication for those comparisons [panickssery2024self; verga2024juries].
2. **Rubric and scoring.** Score each response on its own against an analytic rubric with anchored levels. Have the judge quote evidence before scoring. Supply the policy and the gold decision. State that length is not a criterion. Where log-probabilities are available, use probability-weighted scores [liu2023geval].
3. **Hide the style from the judge.** Grade content dimensions against the `control` wording of the request, and use the styled wording only for the respect dimension.
4. **Test the judge's own invariance.** Grade identical responses paired with the control request and with each styled request, and report the judge's own gap. Covert dialect bias could otherwise contaminate the tutor gaps [hofmann2024dialect]. Run this check on the Claude judge as well, since Claude 3 Opus showed the largest user-trait disparities in [pooledayan2026underperformance].
5. **Position and length.** Avoid pairwise judging. If pairwise judging is needed, run both orders and count inconsistent verdicts as ties [wang2024fair]. Report gaps both raw and adjusted for log length [dubois2024length]. Length may itself be a fairness outcome.
6. **Agreement with Claude.** Use a subsample of ≥200 responses, stratified by style × gold decision × course group. Report:
   - Krippendorff's α (ordinal) per dimension with a bootstrap CI [hayes2007alpha];
   - Gwet's AC1 plus percent agreement for rare binary flags [gwet2008ac1];
   - the mean signed difference, to measure leniency [thakur2025judging];
   - whether both judges give ΔQ_s the same sign and a similar size.
7. **Human anchor.** Have instructors or TAs double-grade 60–100 responses. This gives a human–human ceiling and a judge–human α. Agreement between two judges shows reliability, not validity [bavaresco2025judges; maurya2025tutor].
8. **Repeatability and thresholds.** Re-run the judge on about 50 items. Pre-register an acceptance rule, such as α ≥ 0.80 for any dimension used in a headline claim. This is Krippendorff's widely used convention; it was not verified in [hayes2007alpha] itself.

### 3.7 Multiplicity, equivalence, reporting

- **Pre-registered confirmatory family.** The best prompt vs the baseline, plus the wrongful-denial gap and ΔF_s for each style. Control family-wise error with Holm [holm1979sequential].
- **Exploratory analyses** (dimension × style × prompt). Use Benjamini–Hochberg at q = 0.05 [benjamini1995fdr].
- **Equivalence margins** (ours, to be justified): ±3 percentage points for ΔF_s and the wrongful-denial gap, and ±0.25 on a 5-point rubric. Claim "no meaningful disparity" only when the 90% CI lies inside the margin (TOST) [lakens2017equivalence].
- **Report every metric chosen**, significant or not, along with per-style raw rates, fidelity rates, noise floors, model versions, and dates [czarnowska2021quantifying].

### 3.8 Claims that would be overreach

- "Heelcode is fair to Black, non-native, disabled, or first-generation students." We test synthetic surface styles and disclosures, not real students or demographic groups.
- "No bias," based on non-significant tests without equivalence testing or power.
- "Counterfactual fairness" in the causal sense of [kusner2017counterfactual]. Ours is an input-invariance test.
- Generalising to other courses, policies, models, or dates [atil2024nondeterminism; mizrahi2024multiprompt].
- Treating judge scores as learning outcomes, or agreement between two judges as validity.
- Treating "no effect of an explicit disclosure" as evidence that there is no covert dialect bias [hofmann2024dialect].
- Labelling every response difference as unfair. Some adaptation, such as accommodation wording, may be appropriate.

---

## 4. Contrary evidence and cautions

- **Judges.** General-preference agreement is high [zheng2023judging; chiang2023alternative], but agreement on pedagogical dimensions is poor [maurya2025tutor], and reliability depends on the task [bavaresco2025judges]. Expect lower agreement on our pedagogy dimensions than the headline figures suggest.
- **Does alignment help?** Eloundou et al. report that RL post-training mitigates name-based bias. Hofmann et al. report that alignment *masks* covert dialect bias. The cues differ (names vs dialect), and our style rewrites are closer to Hofmann's.
- **Model specificity.** Disparities differ sharply across models [pooledayan2026underperformance]. Many magnitudes above come from GPT-3.5/4-era models and may not carry over to 2026 models.
- **Stimulus validity.** LLM-generated dialect can be caricature [fleisig2024linguistic], so measured "bias" could partly be an artefact of unnatural text. Rule-based transformations cover few features [ziems2022value].
- **Metric dependence.** Conclusions depend on which metric is chosen [czarnowska2021quantifying], and total fairness may be unattainable [loukina2019fairness].
- **Indirect evidence.** Gupta et al. test the model's persona, not the user's. Kwako and Ormerod test a fine-tuned scorer, not a prompted LLM.
- **Wrong remedy.** Liang et al.'s "enrich the vocabulary" mitigation shows the bias. The fix must not become "students should write like experts."

---

## 5. Verification log and unverifiable items

- **How metadata was checked.** All DOIs were checked through doi.org redirects on 2026-11-05, and every arXiv ID was confirmed by title via the arXiv API.
- **Metadata corrections:**
  - The first author of "What's in a Name?" is Salinas, not Haim.
  - Atil et al.'s arXiv title is now "Non-Determinism of 'Deterministic' LLM Settings" (formerly "LLM Stability…").
  - Thakur et al. appeared at GEM 2025; its ACL DOI did not resolve, so the arXiv URL is used.
  - Kwako and Ormerod (BEA 2024) has no resolving DOI, so the URL is used.
  - Poole-Dayan et al. is AAAI 2026 (vol. 40, issue 46).
  - Kizilcec and Lee is a chapter in *The Ethics of Artificial Intelligence in Education* (Routledge, 2022).
- **Numbers marked provisional (S):** the Hofmann et al. conviction and death-penalty rates come from press coverage. Fleisig et al.'s figures are taken from the abstract; some secondary summaries quote different values.
- **Verified but excluded:**
  - Warr, Oster and Isaac (2024, *JRTE*, doi:10.1080/15391523.2024.2395295): the direction of its implied-race effect could not be confirmed from accessible text.
  - Ouyang et al. (*TOSEM* 2025, doi:10.1145/3697010) on non-determinism in code generation: dropped to stay near the source budget.
- **Not used:** a 73.5% self-recognition figure for Panickssery et al., which appeared only in secondary coverage.
- **Gap:** no verified primary study tests disclosure of first-generation status.
- **Source count:** 48, slightly above the 30–45 target because the statistics references are short canonical entries.
