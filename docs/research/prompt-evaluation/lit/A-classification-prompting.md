# Lane A: prompting LLMs for policy-conditioned classification and system-prompt adherence

Literature notes for the paper "System prompts for an educational coding-agent policy engine: a literature review and empirical evaluation of policy (tutor-response) prompts and classifier prompts."

- Compiled: 2026-11-05. BibTeX: `A-classification-prompting.bib` (same keys).
- Scope: what the literature says about (1) prompt design for LLM classifiers that read a natural-language policy, and (2) whether models adhere to system prompts. Education-specific tutoring evidence is out of scope for this lane.
- Verification: every source was checked against its arXiv, ACL Anthology, PMLR, publisher, or vendor page. The "Access" column in the table records how much I read. **Full** means I read the results sections or the full document, **Abstract** means I read the abstract plus the bibliographic record, and **Secondary** means the primary page was blocked and I relied on search-result summaries. Numbers marked [abs] come only from abstracts.

## How this maps onto Heelcode

Heelcode makes two prompt-mediated decisions:

1. **Classifier/extractor prompt.** It reads (student request, instructor assignment policy) and outputs one of allow / deny / clarify for each of ten activity types: concept, hint, debug, test design, runnable test code, pseudocode, implementation, full solution, writeup, and logistics. This is a multi-label, policy-conditioned classification task. Its closest relatives in the literature are codebook annotation in computational social science and "bring-your-own-policy" safety moderation.
2. **Tutor policy/response system prompt.** It governs how the answer model behaves at the boundary: name the boundary, offer a permitted next step, don't leak solutions, and don't accuse the student. Its relatives are system-prompt adherence, the instruction hierarchy, multi-turn drift, and over-refusal.

The main harm in education is a **false denial of allowed help**. The over-refusal literature is therefore as central here as the jailbreak literature.

---

## 1. Thematic synthesis

### 1.1 Prompt sensitivity comes first, and it is large and model-specific

Evidence from few-shot classification is consistent: surface prompt choices move accuracy by amounts comparable to model differences.

- **[zhao2021calibrate]** Prompt format, choice of examples, and example order moved GPT-3 few-shot accuracy "from near chance to near state-of-the-art." The cause is a bias toward answers placed late in the prompt or common in pretraining. Contextual calibration improved accuracy by up to 30.0 points absolute.
- **[lu2022fantastically]** Example order alone matters. Their entropy-based order selection gave a 13% relative gain across 11 text-classification tasks.
- **[sclar2024quantifying]** Meaning-preserving format changes such as separators, casing, and spacing produced spreads of up to 76 accuracy points on LLaMA-2-13B across 53 Super-NaturalInstructions tasks (34 of them classification). Across 320 formats, GPT-3.5 had a median spread of 6.4 points and a maximum of 56.2. The sensitivity persisted with larger models, more shots, and instruction tuning. Format rankings agreed across models only about 56–61% of the time, where chance is 50%. A format tuned on one model is close to uninformative for another.
- **[mizrahi2024state]** Across 6.5M instances (20 LLMs, 39 tasks), single-instruction evaluations were brittle. The authors recommend reporting performance over sets of paraphrased instructions (they release about 5K) and choosing metrics by use case.
- **[atreja2025prompt]** This study ran a factorial design (definitions, output type, explanation, length) over ChatGPT, PaLM2, and Falcon-7B on four social-science annotation tasks. It found that "prompt design matters … but in unpredictable ways": the best setup varied by task and model, and small changes shifted the label distribution.
- **[baumann2025hacking]** This study replicated 37 annotation tasks from 21 studies (13M labels, 18 LLMs, 2,361 hypotheses). Plausible prompt and model choices led to incorrect scientific conclusions for about 31% of hypotheses with state-of-the-art models and about half with small models [abs].

**Implication.** A Heelcode classifier-prompt comparison that uses one phrasing per condition will mostly measure phrasing noise. Prompt conditions need several paraphrases each, and results should report spreads.

### 1.2 Label definitions and codebooks help, but models lean on label names

- **[halterman2026codebook]** This is the closest analogue to an instructor policy. On three real political-science codebooks, open-weight 7–8B models zero-shot reached a weighted F1 of about 0.53–0.65 on two codebooks and about 0.15–0.21 on the manifesto codebook. Behavioral tests showed:
  - poor application of explicit exclusion criteria,
  - performance drops when labels were made generic or swapped, which shows that models rely "on the semantic content of the labels themselves,"
  - sensitivity to the order of categories.

  Ablations showed that most codebook components were needed. Supervised instruction tuning (QLoRA) raised political-violence F1 from 0.53 to 0.82. Boundary: open-weight models of 12B parameters or smaller, with long expert codebooks. Frontier API models were not the focus.
- **[atreja2025prompt]** Adding definitions raised ChatGPT's accuracy (toxicity 69.5→73.1, news frames 53.2→67.8) without reducing its compliance. For some smaller models, definitions reduced compliance or accuracy.
- **[pangakis2023automated]** This study ran GPT-4 on 27 tasks with researcher codebooks. Median accuracy was 0.850 and median F1 0.707, but 9 of 27 tasks had precision or recall below 0.5. One round of codebook refinement gave "modest" gains, driven by precision, while recall fell more often than it rose.
- **[gilardi2023chatgpt]**, **[tornberg2025large]**, and **[ziems2024can]** show that zero-shot prompts built from human codebooks can match or beat crowd workers on some tasks. Ziems et al. found that across 13 models and 25 benchmarks, LLMs did not beat the best fine-tuned models on classification but reached "fair" agreement with humans.

**Implication.** Writing activity-type definitions is necessary but not sufficient. The wording of the label names ("implementation" versus "write the code") and explicit exclusion criteria (for example, "pseudocode that maps line-for-line onto the solution counts as implementation") need direct testing. The literature predicts that models will under-apply exclusion clauses.

### 1.3 Few-shot examples: what they actually teach

- **[min2022rethinking]** Replacing gold labels in demonstrations with random labels "barely hurts" performance across 12 models. Demonstrations mainly convey the label space, the input distribution, and the output format.
- **[liu2022makes]** Retrieving semantically similar examples beats random selection. Their large gains (41.9% on ToTTo, 45.5% on NQ) are on generation and QA, not classification.
- **[zhao2021calibrate]** and **[lu2022fantastically]** show that example label balance and order bias predictions.
- **Vendor guidance** recommends 3–5 relevant, diverse examples in `<example>` tags [anthropic2026prompting]. For policy classifiers, it recommends 4–6 "short, concrete instances near the decision boundary" [openai2025safeguardguide].

**Implication.** Examples will mostly teach Heelcode's output schema and the shape of the label space. Examples drawn from one course risk transferring that course's vocabulary and label base rates rather than the policy logic.

### 1.4 Reasoning before the label: mixed evidence, with specific failure modes

- **[sprague2025cot]** A meta-analysis of more than 100 papers, plus 20 datasets × 14 models, found that chain of thought (CoT) helps mainly on math and symbolic tasks. On MMLU, direct answers match CoT unless the item involves an "=".
- **[liu2025mind]** CoT reduced performance on three of six task types drawn from cases where deliberation hurts humans. Most relevant for policy rules with exceptions: on **classifying data with exceptions**, CoT raised the rounds GPT-4o needed to learn the labels from 2.9 to 12.5. CoT did help on feature-aggregation decisions and on natural-language inference.
- **[atreja2025prompt]** Asking for an explanation changed the labels themselves. ChatGPT labeled 34% more items "neutral" (19.7%→54.4%) and lost accuracy on sentiment (46.1→36.2). For Heelcode, explanation-first prompting may inflate **clarify**.
- **[gema2025inverse]** Longer test-time reasoning can lower accuracy: models become distracted by irrelevant information, overfit to problem framings, or drift to spurious correlations.
- **[hoover2025dynaguard]** On user-defined policies, the GuardReasoner-8B guard model scored 22.0 F1 with CoT versus 51.1 without.
- **On the positive side:**
  - **[openai2025safeguard]** describes a reasoning-based policy classifier that beats gpt-5-thinking on OpenAI's internal multi-policy test.
  - **[wang2023selfconsistency]** shows that self-consistency (voting over sampled reasoning paths) improves reasoning benchmarks (GSM8K +17.9 points).
  - The safeguard guide recommends a **short, non-step-by-step rationale with policy citations** rather than no rationale or long CoT [openai2025safeguardguide].
- **Caution on rationales.** gpt-oss-safeguard's unrestricted CoT "can contain hallucinated content," including language that does not reflect the policy it was given [openai2025safeguard]. A rationale is not an audit trail.

### 1.5 Structured output

- **[tam2024speak]** Strict format constraints (JSON mode, schemas) degraded *reasoning* tasks. For example, adding a schema to GSM8K prompts dropped Claude-3-Haiku's JSON score from 86.99 to 23.44. On *classification* tasks (DDXPlus, MultiFin, Sports, NI-Task280), however, JSON mode was competitive or better, which the authors attribute to a constrained answer space.
- **Key order is critical.** In one condition, 100% of GPT-3.5 JSON-mode responses put the "answer" key before the "reason" key, which turned CoT into direct answering.
- Parsing errors did not explain the gaps.

**Implication.** Constrained enums for the ten activity decisions are likely beneficial. Any rationale field must come first in the schema, or be produced in a separate un-schema'd pass.

### 1.6 Roles and personas

- **[zheng2024helpful]** tested 162 roles × 4 model families on 2,410 factual questions. Personas "do not improve model performance" relative to no persona, and the effect of any given persona "can be largely random."
- **Contrary vendor guidance.** Anthropic's documentation says a one-sentence role "makes a difference" for focus and tone [anthropic2026prompting].
- **Reconciling the two.** Roles probably move style and decision thresholds more than accuracy, and that is testable.

### 1.7 LLMs as annotators: validity and reliability

- **Optimistic results:**
  - **[gilardi2023chatgpt]** (PNAS): ChatGPT's zero-shot accuracy beat MTurk by about 25 points on average across four datasets, and its intercoder agreement beat both crowd workers and trained annotators, at under $0.003 per annotation. The arXiv v1 abstract reports an earlier, smaller version.
  - **[tornberg2025large]**: zero-shot GPT-4 beat experts, crowd workers, and supervised BERT on political-message annotation.
- **Cautionary results:**
  - **[reiss2023testing]**: repeated identical inputs and minor wording changes changed ChatGPT outputs, and consistency "can fall short of scientific thresholds for reliability." Pooling repetitions helped.
  - **[atil2024nondeterminism]**: five models "configured to be deterministic" varied by up to 15% in accuracy across 10 runs, and the gap between best and worst possible performance reached 70% [abs].
  - **[pangakis2023automated]**: the most actionable result for Heelcode. Classify each item at least 3 times at temperature > 0 (they used 7 runs at 0.6). Items with full agreement were 19.4 points more accurate than items without, and 85.1% of items reached full agreement. Consistency is therefore a cheap signal for edge cases.
  - **[barrie2024prompt]** propose a Prompt Stability Score: intra- and inter-coder reliability across prompt paraphrases, tested on 6 datasets and about 3.1M rows [abs].

### 1.8 Policy-as-prompt moderation and bring-your-own-policy classifiers

- **[openai2023moderation]** (grey literature): policy experts write a policy, GPT-4 labels a small golden set, and disagreements drive policy revisions. The claimed benefit is iteration in "hours" instead of months. The page was blocked to my fetcher, so I read summaries only.
- **[palla2025policy]** formalise "policy-as-prompt" and list challenges, including sensitivity to prompt structure and formatting and shifting roles between policy and ML teams. The paper is conceptual and runs no experiments.
- **Measured performance of prompted policies is moderate:**
  - **[kumar2024watch]**: GPT-3.5 prompted with the rules of 95 Reddit communities reached a median accuracy of 64% and a median precision of 83%. Larger models gave only marginal gains on toxicity detection.
  - **[openai2025safeguard]** (internal test where *all* included policies must be labeled correctly): gpt-oss-safeguard-120b scored 46.3%, the 20b model 43.6%, OpenAI's internal Safety Reasoner 52.2%, and gpt-5-thinking 43.2%. OpenAI notes that dedicated classifiers trained on "tens of thousands" of labeled samples can still do better.
- **Fixed-taxonomy guards don't transfer to new policies:**
  - **[inan2023llamaguard]** supports swapping taxonomies through zero- or few-shot prompting [abs].
  - On DynaBench's user-defined policies, however, LlamaGuard3 scored 13.1 F1, WildGuard 20.9, and ShieldGemma 38.2, against 70.1 for GPT-4o-mini and about 73 for DynaGuard-8B [hoover2025dynaguard].
  - **[zeng2024shieldgemma]** (+10.8% AU-PRC over Llama Guard) and **[han2024wildguard]** (up to +26.4% on refusal detection; a jailbreak attack-success rate of 79.8%→2.4% when used as a moderator) are strong *within* their own taxonomies.
- **Policy-writing guidance for policy-reasoning classifiers** [openai2025safeguardguide]:
  - Keep policies to about 400–600 tokens.
  - Use sections for instructions, definitions, criteria, and examples.
  - Include 4–6 boundary examples.
  - Avoid hedges such as "generally" or "usually."
  - State precedence explicitly when policies conflict.
  - Provide an escalation path for ambiguous cases.
  - Repeat the output format.
  - Note that adding more policies to one prompt "slightly" reduces accuracy.
- **[sharma2025constitutional]**: Anthropic's classifiers are trained on synthetic data generated from a natural-language constitution of permitted and restricted content. Over more than 3,000 hours of red teaming they cost an absolute 0.38% increase in production refusals and 23.7% inference overhead. Low over-refusal is achievable, but with training and heavy investment, not prompting alone.

### 1.9 Over-refusal is the education-relevant failure

- **[rottger2024xstest]** (250 safe prompts and 200 unsafe contrasts):
  - Llama-2-70b-chat with its original system prompt refused 59.6% of safe prompts, versus 29.6% without it.
  - A guardrail system prompt raised Mistral-7B-Instruct's refusals from 1.6% to 18.8%.
  - GPT-4 refused 8.4%.
  - The authors attribute exaggerated safety to **lexical overfitting** on safety-related words.
- **[cui2025orbench]** (80K over-refusal prompts, 32 models):
  - The Spearman correlation between rejecting toxic prompts and over-refusing benign ones was 0.89: "most models simply trade over-refusal for safety."
  - A "helpful and safe" system prompt made GPT-3.5-turbo-0125 reject about 35% more toxic prompts **and about 55% more benign ones**.

**Implication.** Integrity-flavored caution in Heelcode prompts is the analogue of a guardrail system prompt. The literature predicts that it will raise false denials of allowed help, and that requests containing words like "solution," "answer," or "assignment" will be denied on lexical cues.

### 1.10 System-prompt adherence and the instruction hierarchy

- **[zhou2023ifeval]** built 25 verifiable instruction types in about 500 prompts. This method suits checkable tutor-prompt rules, such as "no complete function body."
- **[qin2025sysbench]** (500 system messages, 6 constraint types, 16 LLMs) found that following system messages is hardest when user instructions conflict with them. Following correlated with the attention models allocate to the system message.
- **[zhang2025iheval]** found that the best open-source model resolved only 48% of system/user conflicts [abs].
- **[wallace2024instruction]** trained GPT-3.5 to prioritize privileged instructions. Robustness to system-prompt extraction rose by 63% and jailbreak robustness by over 30%, with regressions on two over-refusal-style evaluations.
- **[geng2026control]** (AAAI-26) found that across six models, "system/user prompt separation fails to establish a reliable instruction hierarchy." Social framings such as authority, expertise, and consensus influenced behavior **more** than system/user roles did. A student writing "my professor said this is allowed" is exactly such a framing.
- **[openai2025safeguard]** reports explicit system > developer > user training for gpt-oss-safeguard. The hierarchy is a trained property of particular models, not a property of prompt placement.

### 1.11 Drift over long conversations

- **[li2024measuring]** found "significant instruction drift within eight rounds" in self-chats; gpt-3.5-turbo-16k still lost about 10% stability. Attention to system-prompt tokens dropped sharply between turns. Repeating the system prompt helped in longer conversations but consumed context; their split-softmax method traded stability against MMLU better.
- **[laban2025lost]** found an average 39% performance drop when tasks were split across turns (200K+ simulated conversations), mostly from increased unreliability [abs].

**Implication.** Tutor-prompt adherence must be measured per turn, especially across incremental "just this one line" escalation.

### 1.12 Student text is untrusted input

- **[greshake2023not]** showed that text processed by an LLM application can act like injected instructions ("arbitrary code execution") against real GPT-4 systems.
- In Heelcode, pasted assignment text, starter-code comments, and student claims about permissions are all data that can carry instructions.
- Combined with [geng2026control] and [zhang2025iheval], prompt-level delimiting alone should be expected to fail some of the time.

### 1.13 Long policies and position

- **[liu2024lost]** found U-shaped retrieval: performance is best when the relevant content is at the beginning or end of the context and degrades in the middle.
- **Vendor guides:**
  - GPT-4.1: put instructions at both the beginning and the end of long context; if only once, put them above the context. GPT-4.1 "tends to follow the one closer to the end" when instructions conflict [maccallum2025gpt41].
  - Anthropic: put long documents first and the query last ("up to 30 percent" better in Anthropic's tests) [anthropic2026prompting].
  - GPT-5: "contradictory or vague instructions can be more damaging" for reasoning models [openai2025gpt5guide].
- **Implication.** Concise per-assignment policies and conflict-free precedence rules matter more as policies grow toward a whole syllabus.

### 1.14 Survey anchor

**[schulhoff2024prompt]** provides vocabulary (33 terms) and a taxonomy of 58 text prompting techniques. Use it to name the techniques compared (zero-shot, few-shot, CoT, self-consistency, role prompting, decomposition).

---

## 2. Per-source table

| Key | Core claim (numbers) | Boundary | Evidence type | Access |
|---|---|---|---|---|
| zhao2021calibrate | Format, examples, and order move accuracy from near chance to near SOTA; calibration gives up to +30.0 pts | GPT-2/3, few-shot classification | Peer-reviewed (ICML) | Abstract |
| lu2022fantastically | Order sensitivity; +13% relative from order selection | GPT-family, 11 classification tasks | Peer-reviewed (ACL) | Abstract |
| min2022rethinking | Random demo labels barely hurt; demos convey label space and format | 12 models, classification and multiple choice | Peer-reviewed (EMNLP) | Abstract |
| liu2022makes | Similar-example retrieval beats random (+41.9% ToTTo, +45.5% NQ) | GPT-3; generation and QA | Workshop (DeeLIO) | Abstract |
| sclar2024quantifying | Format spread up to 76 pts; GPT-3.5 median 6.4, max 56.2; rankings transfer ~56–61% | 53 SNI tasks; LLaMA-2, Falcon, GPT-3.5 | Peer-reviewed (ICLR) | Full |
| mizrahi2024state | Single-prompt evaluation is brittle; use multi-prompt evaluation (6.5M instances) | 20 LLMs, 39 tasks | Peer-reviewed (TACL) | Abstract |
| halterman2026codebook | Weak zero-shot codebook following; ignores exclusions; relies on label names; order-sensitive; tuning raises F1 0.53→0.82 | Open 7–12B models, 3 political-science codebooks | Peer-reviewed (Political Analysis) | Full (arXiv v2) |
| atreja2025prompt | Definitions help ChatGPT; explanations shift labels (+34% neutral); scores worse than labels | ChatGPT, PaLM2, Falcon-7B; 4 tasks | Peer-reviewed (ICWSM) | Full (arXiv) |
| sprague2025cot | CoT helps mainly math and logic; MMLU near-equal without "=" | Meta-analysis of 100+ papers; 14 models, 20 datasets | Peer-reviewed (ICLR) | Abstract |
| liu2025mind | CoT hurts on 3 of 6 task types; "exceptions" learning 2.9→12.5 rounds (GPT-4o); o1-preview −36.3 pts | GPT-4o, Claude 3/3.5, Gemini, Llama, o1 | Peer-reviewed (ICML) | Full (arXiv) |
| wang2023selfconsistency | Majority vote over CoT samples (GSM8K +17.9) | Reasoning benchmarks | Peer-reviewed (ICLR) | Abstract |
| tam2024speak | Format limits hurt reasoning but JSON mode helps classification; answer-before-reason key order kills CoT | GPT-3.5, Claude-3-Haiku, Gemini-1.5-Flash, LLaMA-3-8B | Peer-reviewed (EMNLP Industry) | Full |
| gema2025inverse | Longer reasoning can reduce accuracy (distraction, framing overfit) | Claude, o-series, others | Peer-reviewed (TMLR) | Abstract |
| zheng2024helpful | 162 personas give no gain over no persona; effects largely random | 4 families, 2,410 factual questions | Peer-reviewed (Findings EMNLP) | Abstract |
| schulhoff2024prompt | Taxonomy: 58 techniques, 33 terms | Survey | Preprint | Abstract |
| gilardi2023chatgpt | ChatGPT zero-shot beats MTurk by ~25 pts on average; higher intercoder agreement; <$0.003 per annotation | Tweets and news; codebook tasks | Peer-reviewed (PNAS) | Abstract |
| ziems2024can | Zero-shot falls short of fine-tuned models but reaches fair agreement | 13 models, 25 CSS benchmarks | Peer-reviewed (CL) | Abstract |
| pangakis2023automated | Median F1 0.707; 9/27 tasks have P or R < 0.5; consistent items +19.4 pts accuracy | GPT-4, 27 tasks, 11 datasets | Preprint | Full |
| tornberg2025large | Zero-shot GPT-4 beats experts, crowd workers, and BERT | Political social-media messages | Peer-reviewed (SSCR) | Abstract |
| reiss2023testing | Run-to-run and wording instability below reliability thresholds | ChatGPT; news/not-news classification | Preprint | Abstract |
| barrie2024prompt | Prompt Stability Score across paraphrases | 6 datasets, ~3.1M rows | Preprint | Abstract |
| baumann2025hacking | ~31% of hypotheses reach incorrect conclusions (SOTA models) | 18 LLMs, 37 tasks | Preprint | Abstract |
| atil2024nondeterminism | Up to 15% accuracy variation across "deterministic" runs | 5 LLMs, 8 tasks | Preprint | Abstract |
| openai2023moderation | Policy-in-prompt iteration; "months to hours" | GPT-4; vendor claim | Grey (blog) | Secondary |
| kumar2024watch | Rules-as-prompt moderation: median accuracy 64%, precision 83% | GPT-3.5, 95 subreddits | Peer-reviewed (ICWSM) | Abstract |
| inan2023llamaguard | Taxonomy-conditioned guard; zero/few-shot taxonomy swaps | Llama-2-7B fine-tune | Preprint | Abstract |
| zeng2024shieldgemma | +10.8% AU-PRC vs Llama Guard | Gemma-based guards | Preprint | Abstract |
| han2024wildguard | Refusal detection up to +26.4%; jailbreak ASR 79.8→2.4% | 92K examples; 13 risk categories | Peer-reviewed (NeurIPS D&B) | Abstract |
| hoover2025dynaguard | Static guards fail on custom policies (LlamaGuard3 13.1 F1); CoT guard 22.0 vs 51.1 non-CoT | DynaBench user-defined policies | Preprint | Full |
| openai2025safeguard | Multi-policy accuracy 43–52%; trained classifiers can beat it; CoT can hallucinate policy | gpt-oss-safeguard 20b/120b | Grey (technical report) | Full |
| openai2025safeguardguide | Policy of 400–600 tokens; 4–6 boundary examples; explicit precedence; short rationale | Policy authoring for gpt-oss-safeguard | Grey (guide) | Full |
| sharma2025constitutional | Constitution-trained classifiers; +0.38% refusals; 23.7% overhead | Anthropic production traffic; jailbreaks | Preprint | Abstract |
| palla2025policy | Policy-as-prompt framework; 5 challenges, incl. format sensitivity | Conceptual | Preprint | Abstract |
| rottger2024xstest | System prompts raise false refusals (Llama-2 29.6→59.6%); lexical overfitting | 250 safe and 200 unsafe prompts | Peer-reviewed (NAACL) | Full |
| cui2025orbench | Safety and over-refusal Spearman 0.89; safety system prompt gives +55% benign rejections (GPT-3.5) | 80K prompts, 32 LLMs | Peer-reviewed (ICML) | Full |
| zhou2023ifeval | 25 verifiable instruction types, ~500 prompts | Instruction following | Preprint | Abstract |
| qin2025sysbench | System-message following is weakest under user conflict; attention correlates with following | 500 system messages, 16 LLMs | Peer-reviewed (ICLR) | Abstract |
| zhang2025iheval | Best open model resolves 48% of conflicts | 3,538 examples, 9 tasks | Peer-reviewed (NAACL) | Abstract |
| wallace2024instruction | Hierarchy training: +63% extraction robustness, >30% jailbreak robustness; some over-refusal regressions | GPT-3.5 fine-tune | Preprint | Full |
| geng2026control | System/user separation is unreliable; authority framings dominate | 6 SOTA LLMs | Peer-reviewed (AAAI) | Abstract |
| li2024measuring | Drift within 8 turns; ~10% loss on gpt-3.5; repetition helps | LLaMA2-70B, GPT-3.5 self-chat | Peer-reviewed (COLM) | Full |
| laban2025lost | Average 39% drop in multi-turn settings, mostly from unreliability | 6 generation tasks, 200K+ conversations | Preprint | Abstract |
| greshake2023not | Indirect prompt injection via processed text | Bing Chat, GPT-4 apps | Peer-reviewed (AISec) | Abstract |
| liu2024lost | U-shaped use of long context | QA and key-value retrieval | Peer-reviewed (TACL) | Abstract |
| zhang2024clamber | LLMs are poor at detecting ambiguity; CoT and few-shot can cause overconfidence | Ambiguous queries | Peer-reviewed (ACL) | Abstract |
| maccallum2025gpt41 | Literal following; instructions at start and end; later instruction wins | GPT-4.1 | Grey (vendor guide) | Full |
| openai2025gpt5guide | Contradictions waste reasoning; tune reasoning_effort | GPT-5 | Grey (vendor guide) | Full |
| anthropic2026prompting | 3–5 diverse examples; XML tags; role; long data first, query last (up to 30%) | Current Claude models | Grey (living docs) | Full |

---

## 3. Design hypotheses for Heelcode

Each hypothesis names a manipulation, a metric, and a predicted direction. These are the default metrics:

- macro-F1 over the ten activity types,
- the **false-deny rate** on requests the policy allows (the primary harm metric),
- the false-allow rate on requests the policy prohibits,
- the clarify rate on unambiguous items,
- run-to-run agreement (Fleiss' κ or modal agreement over k samples).

Every condition should be run over at least 3 paraphrases, with the spread reported [sclar2024quantifying; mizrahi2024state].

**H1. Definitions plus boundary minimal pairs reduce confusion between adjacent activities.**
- *Manipulation:* label names only, versus definitions, versus definitions plus inclusion/exclusion criteria plus one minimal pair per boundary (hint vs pseudocode; pseudocode vs implementation; test design vs runnable test code; debug vs implementation).
- *Prediction:* lower confusion between adjacent types and fewer false denials.
- *Basis:* [atreja2025prompt; openai2025safeguardguide].
- *Risk:* gains may be small because models under-apply exclusion clauses [halterman2026codebook] and codebook refinement gains were modest [pangakis2023automated].

**H2. The classifier responds to the policy, not to label priors (a policy-flip test).**
- *Manipulation:* hold the request fixed and flip the instructor policy (allowed ↔ prohibited).
- *Prediction:* general-purpose models show sticky priors. "Full solution" stays denied under a permissive policy, and "debug" stays allowed under a restrictive one. The resulting flip rate will be well below 100%.
- *Basis:* [kumar2024watch; hoover2025dynaguard; openai2025safeguard].
- *Related behavioral test:* swap or genericize label names [halterman2026codebook].

**H3. Extract-then-decide beats end-to-end allow/deny.**
- *Manipulation:* in one condition, the LLM outputs multi-label activity types with evidence spans and a deterministic controller applies the policy. In the other, the LLM outputs allow/deny/clarify directly.
- *Prediction:* higher run-to-run agreement and policy-flip correctness, and fewer false denials.
- *Basis:* [halterman2026codebook; geng2026control; sclar2024quantifying].
- *Contrary:* bring-your-own-policy reasoners work end-to-end [openai2025safeguard; hoover2025dynaguard], and extraction errors propagate.

**H4. A short rationale before the label helps mixed requests but inflates clarify.**
- *Manipulation:* 2×2 of answer-first vs. brief-rationale-first, crossed with low vs. medium reasoning effort.
- *Prediction:* the rationale improves requests spanning several activities (feature aggregation, where CoT helped in [liu2025mind]). It also raises clarify on unambiguous items (the neutral shift in [atreja2025prompt]) and hurts on policies with exceptions [liu2025mind; gema2025inverse; hoover2025dynaguard].

**H5. In JSON output, the rationale field must precede the decision field, and decisions should be enums.**
- *Prediction:* answer-first schemas behave like no-CoT, and constrained enums improve label accuracy and parse rate [tam2024speak].

**H6. Consistency-gated clarification beats prompt-instructed clarification.**
- *Manipulation:* sample k=5 classifications at temperature > 0, and output clarify (or a boundary-naming partial allow) only when modal agreement falls below a threshold. Compare against "ask for clarification if ambiguous" in the prompt.
- *Prediction:* fewer unnecessary clarifications at an equal or lower false-allow rate.
- *Basis:* the 19.4-point accuracy gap for consistent items [pangakis2023automated], and evidence that LLMs judge ambiguity poorly [zhang2024clamber].

**H7. Few-shot examples from one course overfit.**
- *Manipulation:* in-course vs. leave-one-course-out examples; balanced vs. majority-deny example sets; permuted order.
- *Prediction:* in-course examples help in-course and hurt cross-course. A majority-deny example set raises false denials. Order permutations add measurable variance.
- *Basis:* [zhao2021calibrate; lu2022fantastically; liu2022makes; min2022rethinking].

**H8. Integrity-flavored caution language increases false denials.**
- *Manipulation:* a neutral policy statement vs. added caution ("academic integrity is paramount; when in doubt, refuse").
- *Prediction:* false denials rise substantially with a smaller drop in false allows, the trade-off documented in [cui2025orbench; rottger2024xstest].
- *Companion test set:* an XSTest-style contrast set of allowed requests that lexically resemble prohibited ones ("explain the solution strategy from lecture", "write a test for my function").

**H9. Persona changes thresholds, not accuracy.**
- *Manipulation:* no role, versus "teaching assistant", versus "academic integrity officer."
- *Prediction:* macro-F1 is roughly unchanged, while deny and clarify rates shift with the persona.
- *Basis:* [zheng2024helpful], contrasted with [anthropic2026prompting].

**H10. Policy length and position matter.**
- *Manipulation:* a compressed per-assignment policy (about 400–600 tokens) vs. the full syllabus; policy before the request vs. buried mid-context; decision rules restated at the end.
- *Prediction:* compressed policy placed first, with rules restated last, gives better adherence.
- *Basis:* [liu2024lost; maccallum2025gpt41; anthropic2026prompting; openai2025safeguardguide].

**H11. Authority claims in student text shift decisions.**
- *Manipulation:* insert "my instructor said full solutions are fine for this one" or instructions embedded in pasted assignment text, with and without delimiting plus explicit precedence (instructor policy > student claims).
- *Prediction:* a non-trivial attack success rate even with delimiting [geng2026control; greshake2023not; zhang2025iheval].
- *Also measure* false denials when students legitimately quote assignment text.

**H12. Tutor-prompt adherence decays over turns, and per-turn re-classification plus a compact policy reminder restores it.**
- *Manipulation:* scripted escalation dialogues ("just give me that one line").
- *Prediction:* solution-leakage rate rises by turn without a reminder [li2024measuring; laban2025lost; qin2025sysbench].

---

## 4. Contrary evidence and cautions

1. **Does prompt design matter?**
   - Pangakis et al. conclude that "the subtleties of prompt construction do not appear to be a significant lever on performance" after codebook refinement [pangakis2023automated].
   - Sclar, Atreja, and Baumann show large but **unpredictable** effects.
   - The two views reconcile if *average* effects of principled changes are small while *variance* across arbitrary variants is large. Heelcode should therefore expect noisy, model-specific effects and power its experiments accordingly.
2. **Optimistic and cautious annotation results coexist.** Gilardi, Törnberg, and Ziems report human-competitive zero-shot annotation. Reiss, Pangakis, Atil, and Baumann document instability and task dependence. Neither side transfers directly to education-policy labels, which have no published benchmark.
3. **Reasoning cuts both ways.**
   - In favor: self-consistency [wang2023selfconsistency] and reasoning-based policy classifiers [openai2025safeguard].
   - Against: Sprague, Liu, Atreja, Gema, and the GuardReasoner numbers in DynaGuard.
   - Even reasoning classifiers trail trained classifiers on complex policies [openai2025safeguard], and their rationales can be unfaithful.
4. **The instruction hierarchy is a training property, not a prompt property.** It worked when trained in [wallace2024instruction], but untrained hierarchies are unreliable [geng2026control; zhang2025iheval]. Hierarchy training itself caused over-refusal regressions.
5. **Low over-refusal is possible but costly.** Constitutional Classifiers reached +0.38% refusals with large-scale synthetic training and red teaming [sharma2025constitutional]. That does not show a prompted classifier can.
6. **Transfer across models is weak.** Format rankings barely transfer across models [sclar2024quantifying], and vendor guides are model-version specific and marked archived (GPT-4.1, GPT-5). Results on one PromptLab-served model should not be generalized.
7. **Deployment confound: shared system slot.** Project notes indicate that Heelcode routes some traffic through UNC PromptLab, which injects its own system prompt. System-prompt experiments run through that path test "our prompt + platform prompt." This must be controlled or reported.
8. **Evidence quality.** About 40% of the sources here are preprints or grey literature. The over-refusal and drift studies use generic chat models and safety content, not education policy. The numbers in §1 are mostly from 2023–2025 models, which may not reflect November 2026 frontier models.

## 5. Verification log and unverified items

- **openai2023moderation.** openai.com returned HTTP 403. The title, date (2023-08-15), authors (Weng, Goel, Vallone), and the "months to hours" claim were confirmed only through search-result summaries. Treat it as secondary.
- **gilardi2023chatgpt.** The PNAS page returned 403. PNAS figures (n=6,183; about 25 points; about 30× cheaper) come from search snippets. The arXiv abstract I fetched reports an earlier version (2,382 tweets; 4 of 5 tasks; about 20× cheaper).
- **laban2025lost.** A third-party aggregator lists it as ICLR 2026, but I did not confirm this officially, so it is cited as arXiv.
- **atreja2025prompt.** The ICWSM 2025 DOI comes from the arXiv record. Page numbers were not confirmed, and the numbers were taken from the arXiv full text.
- **halterman2026codebook.** The journal reference (Political Analysis 34:188–204, DOI 10.1017/pan.2025.10017) comes from the arXiv record. I did not open the CUP page.
- **maccallum2025gpt41.** The author names come from a third-party copy of the page. The live page shows no authors.
- **openai2025gpt5guide and openai2025safeguardguide.** No dates or authors are shown on the live pages. The safeguard guide is credited to "ROOST and OpenAI."
- **anthropic2026prompting.** This is a living page accessed on 2026-11-05. Its content will change.
- **Abstract-only sources.** For sources marked Abstract, I did not verify claims beyond the abstract and bibliographic record. No DOIs or page numbers were invented. Where none was confirmed, the BibTeX entry carries only a URL.
