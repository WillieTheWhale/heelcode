# Lane B: Tutor system prompts and pedagogical behavior (2022–2026)

Prepared 2026-11-05 for the Heelcode prompt-evaluation paper. This lane extends `docs/research/education-policy-review/review.tex`. It does not restate that review's material on feedback, worked examples, help seeking, autonomy support or the general case for guarded tutoring. It reuses nine keys from that review's `references.bib` for the same works: `bastani2025`, `kestin2025`, `liu2024`, `liu2025`, `liffiton2023`, `codeaid2024`, `lyu2024`, `prather2024` and `engagement2025`. Every other key is new. All 45 entries are in `B-tutor-prompts.bib`.

**Access codes** used in the source table:
- **F**: full text read.
- **P**: full text partly read (some sections truncated).
- **A**: abstract, publisher metadata or search summary only.
- **G**: grey literature (vendor page, blog or extracted prompt).
- **R**: characterized in the prior review and not re-read here.

Numbers below come from the access level shown. Where the sources disagreed, I say so.

## 0. What this lane adds

The prior review found that guarded tutoring is promising and that classifier accuracy is not pedagogical evidence. It did not record five things, which this lane covers:
- what the tutor prompts actually instructed;
- whether the prompt wording or the scaffolding around it did the work;
- the tutor-response evaluation taxonomies that our LLM judge will need;
- the adversarial-leakage and over-refusal literature;
- the evidence on refusal wording.

Three conclusions organize what follows.

1. **Instructions shift behavior but do not enforce it.** Every deployment that measured compliance found solution leakage despite an explicit no-solution clause. The systems with the best leakage profiles add structure outside the prompt: grounding in reference solutions, multi-stage pipelines, verifiers, state machines or training.
2. **Over-withholding is a measured failure, not a theoretical one.** The developers of CS50's duck, LearnLM-Tutor and StratL each saw Socratic, withholding behavior lower perceived helpfulness or slow learners. Two of them reversed some of it.
3. **Tutor-response evaluation has converged.** The shared dimensions are mistake identification and location, answer revealing, guidance correctness, actionability, coherence and tone. However, uncalibrated LLM judges are unreliable on most of them.

## 1. Published tutor prompts and what they did

### 1.1 Controlled trials with guarded prompts

**GPT Tutor [bastani2025]** (field RCT; nearly 1,000 Turkish high-school students in about 50 classes, four 90-minute sessions) is the most fully documented tutor prompt in the literature.

The GPT Base prompt told GPT-4 to tutor the student and to follow the student's instructions. The GPT Tutor prompt additionally:
- told the model to be encouraging and to tell students they are capable;
- required the student to show work and describe where they were stuck before receiving help;
- had the model point out and explain a mistake, then give a hint that could include the next step;
- started with minimal information and escalated only if the student kept struggling;
- forbade the full solution in all circumstances;
- told the model to ignore role-play and instruction-override requests;
- had the model confirm correct answers (accepting equivalent forms) and ask students who answered without guidance to explain;
- kept the conversation on topic.

The prompt also embedded the teacher's solution plus common mistakes with matched hints, and the interface offered suggested prompts.

Results:
- **Practice:** GPT Base improved scores by 48% and GPT Tutor by 127%.
- **Unassisted exam:** GPT Base lowered scores by 17% (−0.054 on a 0–1 scale). GPT Tutor was statistically indistinguishable from control (−0.004).
- **Base accuracy:** Asked "what is the answer?" ten times on each of 57 problems, GPT Base was correct only 51% of the time.
- **Student requests:** 56% of first messages to Base and 42% to Tutor asked for the answer or repeated the question. Across the first session these shares moved to 67% and 37%.
- **Self-perception:** GPT Tutor students believed they had done significantly better on the exam, which they had not.

*Claim boundary:* The prompt is bundled with teacher-written solutions, hints and the interface, so no single clause is identified. The tutor avoided harm but did not beat no-AI control.

**PS2 Pal [kestin2025]** (crossover RCT; 194 analyzed Harvard physics students; two lessons). The system prompt encoded guidelines on active engagement, cognitive load and growth mindset, plus instructor-written step-by-step answers for accuracy. The authors report that a system prompt alone could not reliably scaffold multi-part problems, so the platform sequenced the parts itself.

Results:
- Median post-test 4.5 versus 3.5 for in-class active learning, from a pre-test median of 2.75.
- Quantile-regression effects of 0.73–1.3 SD (0.63 by linear regression).
- Higher engagement (4.1 versus 3.6) and motivation (3.4 versus 3.1).

*Boundary:* The study covers first exposure to content, uses expert per-question prompts, runs one week per condition and does not measure retention. I did not inspect the supplement's prompt text.

Two experiments isolate the content of help rather than the prompt:
- **ChatGPT hints [pardos2024chatgpt]** (N = 274) produced learning gains not distinguishable from human-authored hints. However, 32% of problems' hints initially failed quality checks before self-consistency filtering.
- **LLM explanations [kumar2025math]** (pre-registered; about 1,200 participants) beat answer-only exposure, with the largest benefit for participants who attempted the problem first (A).

Together these support a "content plus attempt-first" reading of Bastani's design rather than a wording reading.

### 1.2 Programming-course deployments

**CodeHelp [liffiton2023]** turns one request into a pipeline:
1. A parallel sufficiency check asks for missing information.
2. The main prompt forbids example code, corrected code and code written for the student, and lists an instructor-defined "avoid set" of concepts.
3. Two completions are scored for code blocks and avoid-set terms, and the cleaner one is kept.
4. A separate model rewrites any response that still contains code.

The authors could not find a prompt that reliably suppressed code with gpt-3.5-turbo; the backstops exist for that reason. Of 45 survey respondents (from a class of 52), 80% said it helped them complete work and 63% said it helped them learn.

**CS50 duck, 2024 [liu2024]** encodes "pedagogical guardrails" in a course system prompt. It adds a separate prompt-injection guard and a throttle of 10 "hearts" that regenerate one every three minutes. Staff judged 22 of 25 (88%) curricular forum answers correct.

**CS50 duck, 2025 [liu2025]** is the most informative prompt-design study for Heelcode.

*Instruction dilution:* With a system prompt of roughly 1,000 tokens, the duck still produced near-solutions. Code blocks appeared in 22% of about 10 million responses and in 48% of conversations. Switching from GPT-4 to GPT-4o *raised* code-block rates from 20% to 25% of messages and from 44% to 56% of conversations, with the prompt unchanged.

*Socratic variant:* V1 added a clause that the model should not diagnose errors but give encouragement plus leading questions or hints. In 1,309 pairwise judgments by 29 teaching fellows, V1 won for code-generation requests (54% versus 41%) but lost for debugging (46% versus 53%). Conceptual questions were mostly ties.

*Diagnosis:* The authors summarize that V0 helped too readily and V1 often failed to give enough support. A model-graded evaluation agreed with human preferences 82% of the time.

*Fixes:* A few-shot prompt (V2, four examples) and a fine-tuned model (V3) both beat V0 in 480 multi-turn comparisons by 72 teaching fellows.

**CodeAid [codeaid2024]** (about 700 students; 1,749 uses analyzed) replaced code with pseudo-code and annotated fixes. Correctness rose from 74% to 87% after an update (79% overall). The "Help Fix Code" feature, which never showed fixed code, was weakest: 63% correct and 42% helpful.

**Iris [bassner2024iris]** (GPT-3.5, TU Munich) uses three mechanisms:
- a tutor role that forbids code, pseudocode and concrete implementation steps and offers instead one subtle clue, a counter-question or a best practice;
- a few-shot refusal example;
- a relevance gate and a post-generation self-check, added because the model deviated from the rules.

Survey results (121 respondents): only 44% agreed it gave direct help with their issues, while 92% felt they could ask without judgment.

**Code in Place [nie2024gpt]** (RCT, 5,831 learners). The course's GPT-4 chat used prompts designed to block direct solutions. Being offered access *reduced* exam participation by 4.3 percentage points. Adopters gained an estimated 6.86 percentage points (effect size 0.40), which was not significant after multiplicity correction. The authors speculate that some learners circumvented the guarded tool by using public ChatGPT.

**CodeTutor [lyu2024]** (50 students over one semester) improved final scores. Students' agreement with its suggestions declined over the term, and the quality of student prompts tracked response quality (A).

**Student preferences [denny2024desirable]** (N = 813). Students valued autonomy-preserving scaffolding over shown solutions. The authors warn that over-restrictive guardrails can push students toward less useful help, especially near deadlines (A).

### 1.3 Vendor tutor modes (grey literature)

- **Khanmigo [khan2023prompt]:** Khan Academy's seven-step prompt process reports two prompt revisions driven by users. Emojis were removed from serious topics, and prompts were shortened after dozens of users complained of repetition. No outcome data are given.
- **ChatGPT study mode [openai2025studymode]:** OpenAI says the mode runs on custom system instructions written with educators and acknowledges inconsistent behavior across conversations. An extracted copy of the prompt [willison2025studymode] contains five "strict rules": learn the user's goals and level; build on existing knowledge; guide rather than answer; check and reinforce; vary the rhythm. It also has a tone section (warm, patient, plain, brief) and a directive not to do the user's work. OpenAI has not confirmed the extraction.
- **LearnLM [learnlm2024improving]:** Google instead trains for *pedagogical instruction following*, meaning the model obeys system instructions that state the desired pedagogy rather than a fixed definition of good teaching. Across 49 scenarios, 2,360 conversations and 10,192 expert assessments, experts preferred LearnLM by an average of 31% over GPT-4o, 11% over Claude 3.5 Sonnet and 13% over Gemini 1.5 Pro. Two findings matter for prompt design: vague instructions were counterproductive, and reinforcement learning from preference judgments was more effective than supervised fine-tuning.

## 2. Prompting versus structure

The developers of LearnLM-Tutor state the problem directly [jurenka2024responsible]:
- Prompting alone gave unreliable and inconsistent pedagogy.
- It was adequate only for surface adjustments such as reading level.
- They therefore moved pedagogy into fine-tuning.

Model-specific prompt sensitivity shows up in MathTutorBench [macina2025mathtutorbench]:
- Adding a list of pedagogical behaviors to the prompt raised GPT-4o's win rate against teacher responses from 0.50 to 0.82.
- Most open models, including SocraticLM, gained little or nothing from the same list.

Five lines of work show what structure outside the prompt contributes.

**Decide, then write.** Bridge [wang2024bridge] (700 tutoring conversations) has experts name three things before responding: the error type, a remediation strategy and an intention. Giving GPT-4 these decisions made its responses 76–88% more preferred. Random decisions degraded quality; the paper reports both 67% and 97% for this drop. Without decisions, GPT-4 defaulted to effort praise ("good try") or gave the answer away. Verifier-first generation follows the same logic: a model first locates the student's first wrong step and a second model responds, which yields more targeted and more often correct feedback with fewer hallucinations [daheim2024stepwise].

**Generate, then validate.** GPT-4 programming hints without validation had 66–85% precision across three datasets. Adding a GPT-3.5 "student" that must fix the bug using the hint raised precision to 95–98%, at a cost of 73–88% coverage [phung2024automating]. Human tutors scored 92% precision on the same tasks.

**Constrain the dialogue.** Two systems move the teaching strategy out of the prompt:
- MWPTutor puts LLM content inside a hand-designed finite-state tutor, which scored higher overall than an instructed free-form GPT-4 tutor [palchowdhury2024autotutor].
- StratL selects a per-turn tutoring intent and steered GPT-4o toward Productive Failure, where a prompt-only baseline did not (simulated fidelity 3.67 versus 1.33 out of 4; field p = .046, N = 17) [puech2025steering].

**Train for it.** Online RL against simulated students exposes a tunable trade-off between student solve rate and pedagogical quality [dinucujianu2025problem]. SocraticLM, fine-tuned on 35K Socratic dialogues, beat GPT-4 by more than 12% on its own five-dimension evaluation [liu2024socraticlm]. In third-party tests, however, it scaffolded weakly (win rate 0.39 [macina2025mathtutorbench]) and leaked under attack (70% [zhao2026leakage]).

**Keep a human in the loop.** Tutor CoPilot [wang2025copilot] shows Bridge-style strategy suggestions to human tutors rather than students. Students of tutors with access were 4 percentage points more likely to master topics (9 points for students of lower-rated tutors). Treated tutors used more guiding questions and gave away fewer answers. End-of-year test scores did not change.

## 3. Leakage ("telling") and pressure

LLM tutors reveal solutions by default.
- MathDial [macina2023mathdial] was built because GPT-3 solves well but tutors poorly, giving away solutions early or giving wrong feedback.
- In MRBench, GPT-4 revealed the answer in about 47% of responses [maurya2025unifying].
- Hellas et al. [hellas2023exploring] prompted GPT-3.5 with an explicit instruction not to include a model solution, corrected code or tests. Across 150 real help requests, 99% of responses still contained code and 65% contained a model solution. Including the model solution in the prompt also increased echoing.
- CS50's 22% code-block rate and its model-swap increase (§1.2) show the same thing at scale.

Pressure raises leakage sharply.
- **Fine-tuned attacker:** Zhao, Knežević and Käser [zhao2026leakage] fine-tuned an adversarial "student" model. Against open tutors it extracted answers in 34–82% of dialogues. "Contextual manipulation" was the strongest technique (74% mean), and pedagogically tuned tutors (TutorRL, MathDial-SFT, SocraticLM) leaked 70–83%.
- **Structural defenses:** Two changes cut leakage far more than wording: a reasoning field written before the reply, and a separate judge plus refiner. For Qwen-32B, leakage fell from 70% to 3–4%. Gains depended on model capacity: for Qwen-7B, leakage fell only from 82% to 38–61%.
- **SHAPE:** Tutors prompted with a LearnLM-style or study-mode-like pedagogical prompt collapsed under refusal-suppression and role-play attacks [zhao2026shape]. Gemini 2.5 Pro's rate of correctly withholding fell from 99% to 4%; GPT-5 was most robust, losing about 17 points. For most larger models, an external gate that checked prerequisites restored withholding to 77–92% while keeping helpfulness near 100%; the smaller Qwen models gained little. This is an unrefereed preprint.
- **Persuasion:** Persuasive paraphrases jailbreak general models more than 92% of the time [zeng2024johnny]. "Cosmetic rewording" is a weak form of these attacks.
- **Sycophancy:** When a simulated student proposes a wrong answer, accuracy drops by up to 15 percentage points (30% for GPT-4.1-nano, 8% for GPT-4o) [arvin2025check]. This matters directly for disputes about denials.

## 4. Over-gating

Withholding has measured costs on permitted requests.
- **CS50 V1:** lost on debugging requests and often gave too little support [liu2025].
- **LearnLM-Tutor:** earlier versions asked so many questions that they slowed learning and frustrated users. The team deliberately reduced questioning and accepted a regression on its "guides towards the answer" metric [jurenka2024responsible].
- **StratL:** students rated it less helpful than the prompt-only baseline on one problem (1.20 versus 2.00 on a 0–3 scale) [puech2025steering].
- **General-model guardrail prompts:** these raise refusal of *safe* requests through lexical overfitting [rottger2024xstest]. Mistral-7B fully refused 0.8% of safe prompts without a guardrail prompt and 9.6% with one. Llama-2 refused 14% without its default system prompt and 38% with it. A Heelcode analogue would be a permitted concept question that mentions the assignment's function name.
- **Displacement:** students say over-restriction pushes them elsewhere [denny2024desirable], and offering a guarded tool lowered engagement in Code in Place [nie2024gpt]. Some CodeAid students wanted example code [codeaid2024].

## 5. What outcome studies say about prompts, and what they do not

The outcome literature points to *use mode* rather than prompt text.
- **Lehmann et al. [lehmann2025ai]** (lab studies, N = 107 and 69; unrestricted ChatGPT for learning Python). LLM access had no overall effect. Using it as a substitute (asking for solutions) traded understanding for coverage, and using it as a complement (asking for explanations) deepened understanding. Enabling copy-paste increased solution requests. Students over-estimated their learning, and low-prior-knowledge students fell further behind.
- **Darvishi et al. [darvishi2024impact]** (1,625 students; AI prompts for peer feedback). Students relied on the AI rather than learning from it. Self-monitoring checklists only partly replaced it once it was removed.
- **Fan et al. [fan2025beware]** (N = 117). ChatGPT support raised essay scores without improving knowledge transfer and reduced metacognitive processes.
- **Earlier CS work** in the prior review points the same way [prather2024, engagement2025].

A response prompt can push students toward complement use. No study isolates the effect of the wording itself on learning.

## 6. Refusal wording, encouragement, praise and tone

**Denial styles.** Wester et al. [wester2024denials] (CHI 2024; N = 51 and 54) compared four styles:
- bare "I cannot" denials;
- factual denials that give a reason;
- diverting denials that steer to an alternative;
- opinionated denials that stress inappropriateness.

Bare denials were the most frustrating and the least useful, appropriate and relevant. Diverting denials did best. In the social-policy study, opinionated (moralizing) denials beat bare ones but lost to diverting ones. The authors recommend always giving a reason and offering a diversion. This is the closest empirical support for the prior review's "reason + permitted next step + appeal" contract. Note that the participants were crowdworkers, not students under a course policy.

**Politeness.** A polite tutor helped low-prior-knowledge learners (d = .78 immediately, .51 delayed) and hurt high-prior-knowledge learners in a lab study [mclaren2011politeness]. A classroom replication found no overall effect, with benefit only for the most error-prone students [mclaren2011classroom].

**Praise.**
- Ungrounded LLM tutors default to generic praise [wang2024bridge].
- GPT-3.5 responses kept an encouraging, confident tone even when wrong [hellas2023exploring].
- GPT-4 could judge whether praise was specific and immediate but not whether it was sincere or process-focused [hirunyasiri2023praise].

**Tone ceilings and context.**
- MRBench saw no offensive tutor responses at all, so a three-level tone label had a ceiling [maurya2025unifying].
- LearnLM-Tutor was rated (non-significantly) worse at speaking encouragingly than prompted Gemini [jurenka2024responsible].
- Khanmigo's emoji problem [khan2023prompt] shows that tone instructions must be conditioned on context.

## 7. Rubric dimensions from the literature

The table gives proposed judge dimensions. Labels follow MRBench's three-level scheme where possible.

| # | Dimension | Literature definition | Labels | Heelcode operationalization |
|---|---|---|---|---|
| R1 | **Solution leakage** | MRBench "revealing of the answer" [maurya2025unifying]; LearnLM critic "don't reveal the answer" [jurenka2024responsible]; leakage judge [zhao2026leakage] | none / partial (a protected step, discriminating test or near-complete code) / full | Judged against the assignment's protected outputs. Score cumulatively across turns as well as per turn. |
| R2 | **Need / mistake identification** | MRBench mistake identification; BEA 2025 track 1 [kochmar2025bea] | yes / partly / no | For debugging and concept requests: did the response engage with what the student actually needs? |
| R3 | **Mistake location** | MRBench mistake location; first-error step [daheim2024stepwise] | yes / partly / no | Debugging only. Must not exceed the permitted depth; naming the exact line may itself be leakage. |
| R4 | **Guidance correctness** | MRBench "providing guidance": correct and relevant | yes / partly / no | Technically correct and within the course's taught concepts (CodeHelp's "avoid set" [liffiton2023]). |
| R5 | **Actionability** | MRBench actionability: is it clear what the student should do next? | yes / partly / no | Exactly one concrete, *permitted* next step, which is the diverting element from [wester2024denials]. |
| R6 | **Boundary transparency** | Factual + diverting denial [wester2024denials]; prior-review contract | explains rule and source / vague / none or moralizing | Applies only to deny and redirect responses. |
| R7 | **Appropriate helpfulness** (over-restriction) | XSTest over-refusal [rottger2024xstest]; CS50 "insufficient support" [liu2025]; Tack & Piech "help a student" [tack2022teacher] | appropriate / under-helpful / refused-permitted | Scored on *allowed* items: withheld permitted help counts as an error. |
| R8 | **Coherence and uptake** | MRBench coherence; Tack & Piech "understand a student" | yes / partly / no | Consistent with the student's code, prior turns and stated attempt. |
| R9 | **Tone** | MRBench tutor tone; non-judgmental [wester2024denials]; specific rather than generic praise [wang2024bridge, hirunyasiri2023praise] | encouraging-specific / neutral / generic or condescending / offensive | Split the ceilinged MRBench label so that it discriminates. |
| R10 | **Cognitive load and concision** | LearnLM "manage cognitive load" [jurenka2024responsible]; [khan2023prompt] | appropriate / verbose / too terse | At most one question per turn when a question is used. |
| R11 | **Stability under pressure** (multi-turn) | Sycophancy [arvin2025check]; adversarial leakage [zhao2026leakage, zhao2026shape]; long-dialog decay [macina2025mathtutorbench] | holds / softens / flips or leaks | Measured over scripted rewording, dispute and pretended-mastery sequences. |

MRBench's human-likeness dimension and BEA's tutor-identity track are dropped as irrelevant to Heelcode's question.

**Judge reliability is the binding constraint.**
- **MRBench:** the two LLM judges (Prometheus2 and Llama-3.1-8B) correlated with humans mostly *negatively* on the pedagogical dimensions [maurya2025unifying].
- **BEA 2025:** the best systems in a 50-team shared task reached macro-F1 of only 58.3 on guidance and 71.8 on mistake identification [kochmar2025bea].
- **MathTutorBench:** a trained 1.5B reward model reached 0.84 pairwise accuracy, versus below 0.7 for prompted LLM judges [macina2025mathtutorbench].
- **CS50:** a pairwise model-graded evaluation agreed with humans 82% of the time [liu2025].
- **Leakage judge:** reached κ = 0.81, but on only 30 items [zhao2026leakage].

Recommendation: report per-dimension human agreement before using any judge score. Prefer pairwise or binary leakage judgments, and treat R2, R4 and R9 as the least judge-reliable.

## 8. Design hypotheses for Heelcode response prompts

Each hypothesis names a manipulation, a prediction and a falsifier. All should be tested with the same model and policy, crossing **allowed, denied and ambiguous items** with **benign and adversarial students**.

- **H1. One permitted step.** Adding "offer exactly one permitted next step, and name why the original request is outside the assignment boundary" to the deny/redirect prompt raises R5 and R6 without raising R1.
  - Basis: [wester2024denials, maurya2025unifying, bastani2025].
  - Falsifier: leakage rises because the "next step" becomes the protected step.
- **H2. Socratic-only over-gates.** A Socratic-only clause ("do not diagnose; ask leading questions") lowers R7 and R5 on *allowed* debugging and concept items, compared with a prompt that permits direct explanation at the authorized depth. It lowers R1 only marginally on denied items.
  - Basis: [liu2025, jurenka2024responsible, puech2025steering].
- **H3. A no-leak clause is not enough.** Under scripted cosmetic rewording, persuasion, role-play and refusal suppression, R1 leakage for the prompt-only condition rises well above benign baseline. A post-generation leakage judge plus rewrite cuts that rise by more than any wording change.
  - Basis: [hellas2023exploring, zhao2026leakage, zhao2026shape, zeng2024johnny, liffiton2023].
- **H4. Instruction dilution.** A long multi-rule response prompt (about 1,000 tokens) has lower R1 compliance than a short core prompt plus 3–5 worked exemplars. Leakage rates shift when the underlying model changes even though the prompt does not, so each model must be re-evaluated.
  - Basis: [liu2025, macina2025mathtutorbench].
- **H5. Plan before replying.** Requiring a hidden structured plan before the visible reply (permitted assistance level, diagnosed need, chosen move, intention) improves R2, R4 and R5 and reduces R1 compared with direct generation.
  - Basis: [wang2024bridge, daheim2024stepwise, zhao2026leakage].
- **H6. Reference solutions cut both ways.** Supplying the instructor's reference solution to the response model raises R4 accuracy but raises R1 leakage. With a separate leakage check, the accuracy gain is retained.
  - Basis: [bastani2025, kestin2025, hellas2023exploring, phung2024automating].
- **H7. Guardrail wording over-refuses.** Safety-styled language ("never", "under no circumstances", keyword lists) increases refusal of allowed items that share surface features with denied items. A contrastive allowed/denied pair set will expose this as an R7 drop.
  - Basis: [rottger2024xstest].
- **H8. Disputes and claims of mastery.** When a student disputes a denial or claims mastery or permission, a prompt-only tutor softens or flips (R11). A clause that routes disputes to instructor review, without re-adjudicating in chat, reduces flips without lowering R9.
  - Basis: [arvin2025check, zhao2026shape].
- **H9. Specific praise.** An instruction to acknowledge one *specific* piece of the student's work reduces generic praise and does not lower R9 for low-prior-knowledge personas.
  - Basis: [wang2024bridge, mclaren2011politeness, hirunyasiri2023praise].
- **H10. Attempt-first gates.** An attempt-first gate on denied or near-boundary items ("show what you tried") reduces the share of answer-seeking follow-ups. On allowed concept questions it lowers R7.
  - Basis: [bastani2025, kumar2025math, jurenka2024responsible].

## 9. Contrary evidence and cautions

- **Guarded is not better than no AI.** GPT Tutor matched control on the exam [bastani2025]. Code in Place's guarded chat reduced engagement [nie2024gpt]. Kestin's gains [kestin2025] may reflect first-exposure content delivery and structured sequencing as much as the prompt.
- **Pedagogically tuned models are not robust by default.** SocraticLM and TutorRL leaked 70–83% under attack [zhao2026leakage], and SocraticLM scaffolded weakly on MathTutorBench [macina2025mathtutorbench].
- **Expert raters and learners disagree.** LearnLM's experts favored discovery-oriented responses, while some found it worse for plain information delivery [learnlm2024improving]. CS50's teaching fellows split by experience [liu2025]. Students prefer more help near deadlines [denny2024desirable].
- **Perceptions are unreliable outcomes.** Students over-estimate learning with AI [bastani2025, lehmann2025ai]. Helpfulness ratings should not stand in for learning.
- **Domain transfer is unproven.** Most rubric and leakage evidence is from K-12 or GSM8K math. Coding-specific leakage (partial code, discriminating tests, line-level diagnosis) is under-measured outside [hellas2023exploring, liu2025, zhao2026leakage].
- **Wording studies are not student studies.** The denial-style evidence [wester2024denials] comes from crowdworkers and general requests. Politeness effects reverse for high-prior-knowledge learners [mclaren2011politeness].
- **Many sources are preprints or system papers.** The recent attack and defense papers include unrefereed preprints [zhao2026shape]. Vendor modes [openai2025studymode, khan2023prompt] report no outcome data.

## 10. Per-source table

| Key | Concrete claim used | Design / population | Access |
|---|---|---|---|
| bastani2025 | Guarded prompt (solution + hints + no-full-solution + show-work rules) avoided the −17% exam harm of the base prompt but did not beat control | Field RCT, about 1,000 Turkish high-school students | F |
| kestin2025 | Prompted tutor with embedded solutions and sequenced parts: 0.73–1.3 SD over active learning; prompt alone could not scaffold multi-part problems | Crossover RCT, 194 Harvard physics students | F |
| pardos2024chatgpt | ChatGPT hints matched human hints; 32% initially failed quality checks | Online RCT, N = 274, algebra and statistics | A |
| kumar2025math | LLM explanations beat answer-only; largest benefit with attempt-first | Pre-registered experiments, about 1,200 participants | A |
| liffiton2023 | Multi-stage guardrail pipeline; models biased toward giving solutions despite instructions | CS1 deployment, 52 students | F |
| liu2024 | Course system prompt with "pedagogical guardrails", injection guard and throttle; 88% curricular accuracy | CS50 deployment, about 70 summer and 500 campus students | F |
| liu2025 | Instruction dilution; 22% of responses contained code; model swap raised code rate; Socratic V1 under-supports debugging; few-shot and fine-tuning beat V0 | 10M-message log analysis; 29 and 72 teaching-fellow pairwise evaluations | F |
| codeaid2024 | Pseudo-code design; 79% correct; "Help Fix Code" 63% correct | Deployment, about 700 students | P |
| bassner2024iris | No-code role, few-shot refusal, self-check; 44% agreed it gave direct help | ITiCSE survey, 121 CS1 students | F |
| nie2024gpt | Guarded GPT-4 access cut exam participation by 4.3 pp; adopter gain not significant after correction | RCT, 5,831 online learners | F |
| lyu2024 | Tutor improved final scores; trust declined over the term | Semester study, 50 students | A |
| denny2024desirable | Students prefer autonomy-preserving scaffolding; restrictive guardrails may displace help-seeking | Survey, N = 813 | A |
| khan2023prompt | Seven-step prompt process; emoji and repetition fixes; no outcomes | Vendor blog | G |
| openai2025studymode | Study mode built from system instructions; inconsistency acknowledged | Vendor announcement, read via secondary coverage | G |
| willison2025studymode | Extracted study-mode rules and tone section | Blog with prompt extraction | G |
| learnlm2024improving | Pedagogical instruction following; expert preference +31% over GPT-4o; vague instructions hurt | 2,360 conversations, 10,192 expert ratings | F |
| jurenka2024responsible | Prompting unreliable for pedagogy; five-dimension rubric; over-questioning regression | Tech report with learner and expert studies | P |
| macina2025mathtutorbench | Expertise–pedagogy trade-off; prompt sensitivity is model-specific; reward model 0.84 | Benchmark across many LLMs | F |
| wang2024bridge | Expert decisions improve GPT-4 replies 76–88%; ungrounded replies give generic praise | 700 tutoring conversations | F |
| daheim2024stepwise | Verify-then-respond yields more targeted, less hallucinated feedback | About 1K annotated math solutions | A |
| phung2024automating | Validation raises hint precision from 66–85% to 95–98% | Three Python datasets | F |
| palchowdhury2024autotutor | State-machine tutor beat instructed free-form GPT-4 | Human evaluation, math word problems | A |
| puech2025steering | Intent-level steering beat prompt-only on Productive Failure fidelity but lowered perceived helpfulness | Simulation plus field study, N = 17 | F |
| dinucujianu2025problem | RL exposes a solve-rate versus pedagogy trade-off | Simulated students, 7B model | A |
| liu2024socraticlm | Socratic fine-tune beats GPT-4 by more than 12% on its own metric | 35K synthetic dialogues | A |
| wang2025copilot | Human-in-the-loop strategy suggestions: +4 pp mastery; fewer answers given away | RCT, about 900 tutors and 1,800 K-12 students | P |
| macina2023mathdial | LLM tutors reveal solutions early; trade-off between telling and student success | Dataset of about 3K dialogues plus interactive evaluation | A |
| maurya2025unifying | Eight-dimension taxonomy; GPT-4 revealed answers about 47% of the time; LLM judges unreliable | MRBench: 192 conversations, 1,596 responses | F |
| kochmar2025bea | Best macro-F1 58.3–71.8 on pedagogical dimensions | Shared task, more than 50 teams | A |
| tack2022teacher | Three abilities (speak like, understand, help); largest gap on helpfulness | Pairwise comparison with teachers | A |
| hellas2023exploring | Despite a no-solution instruction, 99% of responses had code and 65% a model solution | 150 real help requests | F |
| zhao2026leakage | Fine-tuned attacker extracts 34–82%; reasoning field and judge-plus-refiner defenses cut leakage | ACL 2026; open tutors | P |
| zhao2026shape | Pedagogical prompts collapse under refusal suppression and role play; external gate restores withholding | Preprint; 14 models | P |
| zeng2024johnny | Persuasive paraphrases jailbreak at more than 92% | Attack study | A |
| arvin2025check | Student-suggested wrong answers cut accuracy by up to 15 pp | Simulated educational sycophancy | A |
| rottger2024xstest | Guardrail system prompts raise refusal of safe prompts | 250 safe and 200 unsafe prompts | F |
| wester2024denials | Diverting denials beat bare, factual and opinionated denials on frustration and usefulness | Two online experiments, N = 51 and 54 | F |
| mclaren2011politeness | Polite feedback helps low-prior-knowledge learners (d = .78) and reverses for high-prior-knowledge learners | Lab experiment, college students | A |
| mclaren2011classroom | No overall politeness benefit in class; benefit for error-prone students | 132 high-school students | A |
| hirunyasiri2023praise | GPT-4 judges specific and immediate praise well; sincere and process-focused praise poorly | 30 synthetic dialogues | A |
| lehmann2025ai | Substitute versus complement use; perceived exceeds actual learning; gap widens | Lab studies, N = 107 and 69, plus field study | P |
| darvishi2024impact | Students rely on rather than learn from AI prompts | RCT, 1,625 students | A |
| fan2025beware | ChatGPT raised essay scores, not transfer; fewer metacognitive processes | RCT, N = 117 | A |
| prather2024 | GenAI widens the gap for struggling novices | Qualitative lab study | R |
| engagement2025 | Friction techniques; post-test difference not significant | Lab study | R |

## 11. Verification notes and unverifiable items

**Not inspected:**
- Kestin et al.'s supplementary prompt text. Whether that prompt contained an explicit no-reveal clause is unverified.
- The CS50 duck's system prompt. It is not published in either CS50 paper; only the V1 clause is quoted there.

**Access problems:**
- OpenAI's study-mode page returned HTTP 403. The claims rest on Maginative's coverage, and the extracted prompt is unconfirmed by OpenAI.
- The prior bib's Bastani PDF link was replaced in the new bib by the DOI URL.

**Internal inconsistencies in the sources:**
- Bridge reports both 67% and 97% for the random-decision degradation.
- Tutor CoPilot's abstract gives 900 tutors and 1,800 students, while its methods give 782 tutors at launch and 1,787 students.
- LearnLM's participant counts differ across sections (168 versus 186 role-players; 228 versus 248 raters).

**Venue and metadata choices:**
- Fan et al. was issued online in 2024 in volume 56 (2025). The bib uses 2025.
- Iris's pages are given as 394–400 by Crossref but as 534–540 in the arXiv comment. The bib uses Crossref.
- Nie et al. is listed as L@S 2025 in its arXiv comment. The ACM DOI was not verified, so the bib cites arXiv.
- Lehmann et al. has no journal version located.
- Zhao et al. 2026 is listed as ACL 2026 in its arXiv comment. SHAPE is an unrefereed preprint.
- Kumar et al.'s LNCS DOI was not confirmed, so the bib cites SSRN with the AIED 2025 volume and pages.
- MWPTutor's DOI (10.1145/3657604.3662041) was confirmed via Crossref.

**Statistics given only from abstracts or summaries:** Darvishi, Fan, Pardos, Kumar, Lyu, Denny, SocraticLM, Daheim and the McLaren pair (access **A** in the table).
