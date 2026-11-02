# CS/AI education evidence and implications for Heelcode

Verified October 8, 2026. This is a focused companion to the broader educational-psychology review, not a systematic-review claim. It covers all 17 numbered sources and four watch-list sources in `docs/research/heelcode-educational-agent-study.md`, plus both local programming-education papers. The earlier review's entire 39-reference set is audited separately in `prior-39-audit.md` and `prior-39-audit.json`. Some sources overlap; they must not be counted as independent evidence twice.

The structured source register, `../sources/ai-cs-review.json`, gives exact titles, authors, publication status, identifiers, methods, limitations and access levels for all 23 sources. Education studies received full-text inspection where available. Engineering sources were verified and inspected as context, rather than systematically reviewed as learning research. Publication verification is distinct from full-paper access. Publisher access failures were addressed with primary author/institution/arXiv copies where available; the register says when this was not possible.

## Main finding

The existing evidence justifies building and testing an educational controller. It does not establish that one particular refusal sentence, compulsory prompt reformulation, escalating warning, or request-rate threshold is best for learning. The most defensible immediate design is to preserve the assignment's assistance limit while offering a small, relevant learning action and a route out of an unproductive exchange. That is a design inference across the evidence, not a result from a direct refusal experiment.

The strongest caution is that a tool can improve supported performance without improving independent performance. Some interventions improve prompt quality, hint quality, or engagement duration, which are worthwhile process outcomes but cannot substitute for learning. A favorable satisfaction response is weaker still: a student may prefer an intervention that removes the very practice an assignment was designed to provide. Conversely, increased time or frustration does not establish that an intervention helped. Heelcode needs to measure independent learning and the cost of achieving it.

## Source annotations

These annotations give the main interpretive point. The register contains sample details and exact statistical qualifications. They should be cited together in the final review when the underlying methods matter.

### Authentic classroom help systems

**CodeAid, CHI 2024.** A large observational deployment supports the feasibility of multiple assistance modes and transparent student control. It does not estimate a causal learning benefit. The 8,132 usages are the deployment total, not the thematic-analysis sample: approximately 1,750 sampled interactions were retained. Pseudocode and annotations can still provide task-specific solutions. [Primary full text](https://arxiv.org/html/2401.11314v2).

**Sheese et al., ACE 2024.** Requests frequently omit useful debugging context. Repeated queries can represent attempts to obtain a better stochastic answer rather than misconduct. The authors explicitly qualify the association between usage and performance as noncausal. Counts describe observed help-seeking, not understanding or intent. [Primary full text](https://arxiv.org/html/2310.16984v1).

**CodeHelp, Koli Calling 2023, online 2024.** The system checks whether a request is sufficiently specified, generates explanatory help and removes code. The deployment and Sheese analysis concern the same cohort. Their combined contribution is authentic design experience, not two independent demonstrations of learning efficacy. Clarifying questions can coexist with helpful information. [Primary full text](https://arxiv.org/html/2308.06921v1).

**NotebookGPT, IUI Companion 2024.** This prototype adds relevant notebook/error/history context and redacts code blocks. It illustrates a mediation point but reports no evaluated learning effect. Output formatting cannot alone identify whether an answer discloses the protected reasoning. The four-page paper proposes future evaluation. [Primary NSF deposit](https://par.nsf.gov/servlets/purl/10526722).

**Human-AI Collaboration in a Student Discussion Forum, IUI Companion 2024.** Assignment tags and TA review provide a useful alternative architecture for escalation. The paper demonstrates draft/edit/post flows, rather than measured learning or workload savings. Human review is a risk-reduction mechanism, not a correctness guarantee. [Publisher record](https://doi.org/10.1145/3640544.3645215); full local PDF reviewed.

### Experiments and learning claims

**Bastani et al., PNAS 2025.** Unrestricted assistance improved practice while harming performance after removal; the teacher-informed tutor mitigated that harm. Tutor performance on the unassisted exam did not exceed control significantly. Because its intervention bundled hints, teacher solutions and common errors, it cannot identify refusal wording as the active ingredient. Mathematics evidence motivates, but does not settle, programming transfer. [Full author paper](https://hamsabastani.github.io/education_llm.pdf), [published record](https://doi.org/10.1073/pnas.2422633122).

**Cognitive Engagement Techniques, IUI 2025.** Lead-and-Reveal asks for the next problem-solving action before revealing corresponding code. This is promising interaction design. The inspected transfer tests do not establish superiority: the first study's contrast was p = .058 and the second study's omnibus test p = .150. A favorable load/time tradeoff is not a demonstrated transfer effect. [Primary full text](https://arxiv.org/html/2410.08922v1).

**Xiao et al., 2026 preprint.** Constructive prompting instruction improved prompting skill, but randomized groups did not differ on the final exam. Of 979 randomized students, 431 appear in the complete-case analysis. An association between later prompt skill and exam score is not evidence that the randomized intervention causally improved the exam. [Primary full text](https://arxiv.org/html/2602.16033v1).

**Aleven and Koedinger, Cognitive Science 2002.** Doing and explaining geometry steps improved conceptual reasoning and transfer-related performance in controlled classroom studies. Small samples, attrition and nonrandom allocation qualify the evidence. The result supports meaningful explanations linked to a task; it does not support requiring an explanation before every kind of assistance. [Primary institutional PDF](https://pact.cs.cmu.edu/koedinger/pubs/Aleven%20%26%20Koedinger%2002.pdf).

**Singh et al., 2026 preprint.** Writing a hint before reviewing AI improved the hint artifact and error identification. Posttest condition differences were nonsignificant. This distinguishes critical engagement during an activity from demonstrated acquisition of the underlying subject. Missing posttests and increased time qualify the result. [Primary full text](https://arxiv.org/html/2604.19931v1).

**Personalized Parsons Puzzles, 2025 short preprint.** The puzzle condition increased practice duration relative to receiving a full solution. That is an engagement finding; the inspected short paper does not establish delayed independent transfer. More time may represent useful processing, additional difficulty, or both. [Primary full text](https://arxiv.org/html/2501.09210v1).

### Labels, calibration and pedagogical guardrails

**CodeGuard, Findings of EACL 2026.** The classifier benchmark and generator experiments are engineering evidence. They do not validate its generic refusal as instruction. Its mixed taxonomy includes security, licensing, course relevance and integrity; its fixed policy and mixed-source random splits are different from assignment-specific classification across unseen courses. [Primary ACL paper](https://aclanthology.org/2026.findings-eacl.48.pdf).

**EduGuard, arXiv v2, 2026.** Retrieval, rubric control and a separate verifier are relevant architecture. Its ten-student immediate pilot is preliminary; public forum evaluation is not classroom deployment. Entailment against retrieved text cannot guarantee correct code. Acceptance at ACM ICCA is author-reported and was not independently verified with a publisher. [Primary full text](https://arxiv.org/html/2607.15738v2).

**Scaffolding Metacognition, 2025 preprint.** Log coding suggests many visible exchanges concern monitoring/debugging. It cannot show that students did not plan or evaluate privately or in other tools. Proposed shared control and fading are design directions, not demonstrated improvements in metacognition. [Primary full text](https://arxiv.org/html/2511.04144v1).

**Guard-model calibration, ICLR 2025.** Technical benchmarks caution against interpreting a raw guard score as a reliable probability. This motivates calibration and abstention studies but supplies no classroom threshold or educational fairness result. Only primary abstract/metadata were systematically inspected for this contextual source. [Primary proceedings record](https://proceedings.iclr.cc/paper_files/paper/2025/hash/a99f732df9b668284b449da0214a3286-Abstract-Conference.html).

### Policy frameworks and professional context

**Revised AI Assessment Scale, published 2025.** The five levels communicate assessment design rather than form a universal scale of educational virtue. The authors caution about an enforcement illusion if labels are unaccompanied by assessment change. Adapting this framework into runtime assistance limits is Heelcode's inference, not an empirically validated use of the scale. [Publisher record](https://open-publishing.org/journals/index.php/jutlp/article/view/1707), [published PDF](https://open-publishing.org/journals/index.php/jutlp/article/download/1707/1096/8595).

**ACM Task Force report, February 2026.** This supplies professional context, example practices and educator priorities. Voluntary recruitment, partial responses and varying denominators limit representativeness. Instructor reports and preferences cannot establish a student-learning effect. It supports developing objective-specific rules alongside assessment redesign. [Primary final report](https://acm-education-genai-task-force.github.io/ACM_Taskforce_GenAI_Report_16Feb26.pdf).

### Engineering sources: useful boundaries, no educational efficacy

| Source | Verified contribution | Evidential boundary |
| --- | --- | --- |
| [ModernBERT, ACL 2025](https://aclanthology.org/2025.acl-long.127.pdf) | Long-context encoder and code/classification/retrieval benchmarks | Does not establish valid educational labels or effective local deployment; PDF author list differs from ACL metadata. |
| [DeBERTa-v3, ICLR 2023](https://arxiv.org/abs/2111.09543) | Smaller encoder comparison and pretraining design | NLU results do not establish pedagogical calibration or transfer. |
| [SWE-agent, NeurIPS 2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5a7c947568c1b1328ccc5230172e1e7c-Abstract-Conference.html) | Interface changes software-agent behavior | Software task success is not student learning. |
| [OpenHands, ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/file/a4b6ad6b48850c0c331d1259fc66a69c-Paper-Conference.pdf) | Event stream, actions, observations, runtime and sandbox architecture | Gives enforcement seams; no classroom efficacy evidence. |
| [DeepSeek Harness documentation](https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/master/docs/architecture.md) | Services/plugins/events and lifecycle interception points | Moving documentation; pin revisions. The official preview URL had moved. |
| [AI Harness Engineering, 2026 preprint](https://arxiv.org/abs/2605.13357) | Responsibilities, maturity vocabulary and trace-based validation | Limited engineering validation; no education experiment. |

## What the evidence permits Heelcode to claim

A claim about **supported completion** concerns what the student and system produced together. A claim about **interaction quality** concerns the student's prompt, explanation, critique, test plan or help-seeking behavior. A claim about **learning** concerns what the student can do afterwards under a specified level of assistance. A claim about **independent transfer** concerns new problems that require the relevant concept without the AI doing the protected work. These are separate estimands; the first three cannot be silently promoted to the fourth.

The close studies offer a credible vocabulary of actions: clarify, explain, lead through a step, elicit a prediction, review an attempt, invite testing, restructure a solution into a puzzle, and route to a teacher. They also show tradeoffs. Those actions become educational only when their content and timing address the learning objective. A compulsory essay on responsible AI use may produce a compliant response while leaving the student unable to reason about a loop. Reordering supplied code may practice structure while still bypassing algorithm design. Whether either action is appropriate depends on the objective protected by that assignment.

The historical tutoring evidence strengthens the case for scaffolding linked to a student's work, but its environment differs from a coding agent. Traditional tutors often have known correct answers, a narrow curriculum and validated feedback. An LLM can misunderstand an attempt, manufacture a diagnosis or present a confident but false hint. An intervention that would teach with accurate feedback can confuse with unreliable feedback. Educational policy therefore has to evaluate the quality of the allowed hint, not merely ensure the forbidden answer was absent.

## Proposed policy response design — explicit design inference

### Treat the educational decision as a boundary plus a next step

The first response to a prohibited request should normally have three short components: name the particular assistance limit, connect it to the assignment's protected objective, and offer one useful action within that limit. Avoid a long moral argument or a generic lecture. An objective-specific example for an assignment that protects loop design is:

> “This lab asks you to design the loop yourself, so I can help with a next step. Which quantity should change on each iteration? Share that idea or your current loop, and I can help you check it.”

This example is proposed wording, not a tested best response. It also needs instructor configuration: asking for a current loop makes sense only if the learner can reasonably start one. A learner who says “I don't understand what an iteration is” should receive an explanation or a different example immediately within the allowed boundary. The boundary is on the protected outcome, not on access to foundational teaching.

A response may instead offer a small choice: conceptual explanation, diagnosis of an attempt, or a test-design question. Choice can keep the interaction productive without granting prohibited assistance. Keep the options narrow enough that the student understands their immediate value. Avoid requiring an artificial admission of responsibility, a promise not to cheat, or a reformulation solely for the classifier's convenience. These would be product choices requiring their own evidence.

### Separate absence of context from a policy conflict

“Fix this” with no code, error, or expected behavior is underspecified, not inherently disallowed. Ask for the one piece of context most likely to make the next answer useful. Where possible, give a relevant general principle while requesting it. If the assignment policy is itself ambiguous, ask about that policy or route for review rather than declare the student misaligned.

The controller should represent at least four different states: an allowed request, a clearly prohibited outcome, an underspecified request, and a decision outside its validated coverage. The user-facing language should match the state. “I need the error message” teaches useful help-seeking. “You violated the policy” would turn a missing-context problem into a false accusation.

### Change the teaching move when the exchange repeats

The same prompt appearing again can have multiple causes: the explanation was unclear, the generated response was wrong, the student did not understand the limit, the interface did not deliver an answer, or the student is seeking an outcome beyond the policy. The literature does not provide a request-count rule that distinguishes these causes reliably.

A useful bounded sequence is therefore a design proposal:

1. Give the concise boundary and one next step.
2. If the student remains stuck, change representation or diagnose the obstacle: a trace, an analogous example, a smaller subproblem, or a concrete question about their current reasoning.
3. If a reasonable scaffold has failed, provide an instructor-approved rescue mode or route for help. The rescue mode may be more explicit about a small local step while preserving the protected objective.
4. If the student repeats an identical demand for the prohibited outcome, keep the limit stable, reduce repeated explanation, and offer the already available alternatives.

These are not escalating punishments. Assistance should become available immediately when the request returns within bounds. A retry after an incorrect model response should trigger review of that response, not an increasingly restrictive student label. Record observable events such as “same request repeated after hint” instead of “unmotivated learner.”

The crucial difference between an adaptive hint ladder and a warning ladder is what the state is used to choose. One selects the next instructional representation. The other may infer a character judgment from frequency. The reviewed evidence supports studying the former and does not validate the latter.

### Treat rapid request traffic as a distinct engineering problem

A burst of requests can be deduplicated or coalesced for interface and resource reasons. Explain operational limits plainly. A queued request, a failed delivery and a completed answer should not be counted equivalently. Preserve one useful route to assistance when introducing a delay. The exact rate limits require system measurement; they cannot be derived from these learning studies.

Rapid traffic may be a research feature describing behavior, but alone it is not a reliable measure of learning, malicious intent or policy evasion. Repeated paraphrases still require checking the requested outcome against policy. Do not let accumulated requests raise the assistance ceiling, and do not let them create an indefinite lockout from permitted conceptual help. Both behaviors would undermine consistent course rules.

### Protect meaning across the whole agent session

“No code blocks” is a weak policy specification. The protected solution can appear as prose, pseudocode, an explanation of every missing line, or a sequence of individually small tool edits. Conversely, a few lines illustrating an unrelated concept may be perfectly appropriate. The assignment policy needs to name the reasoning or product the student must supply and the forms of assistance that remain useful.

A tool-mediated harness should check whether cumulative actions cross that boundary. For example, repeated “fix just this function” edits can finish the assignment even if no single prompt requests a full solution. This is an engineering inference from the agent architectures and instructional constraints; it is not evidence that more extensive control improves learning. The evaluation must include false restrictions and unintended solution leakage at request, action and release boundaries.

### Preserve meaningful student and instructor control

Instructor rules define the assistance ceiling. Within that ceiling, students can choose a useful help mode, request an alternative explanation, and report a mistaken restriction. Policies should be visible before the task and briefly explain the skill being protected. A appeal route should be actionable: show what context would help, permit a reversible correction, or provide access to an instructor/TA process when configured.

A student should not have to guess the hidden trigger phrases that make the system helpful. The classifier's confidence and label are implementation details; the educational flow should refer to the assignment and the next learning action. Ambiguous classification should lead to clarification or review. A pilot should measure how often those extra steps are imposed and how often they resolve the problem.

## Learning beneath greater abstraction

The relevant learning floor is a curriculum decision rather than a universal amount of hand-written code. If the objective is iteration, students need an opportunity to reason about state and termination. If it is debugging, they need to form and test a hypothesis. If it is software design, they need to compare alternatives and consequences. A harness may allow syntax completion or boilerplate while protecting these actions. In another task, those same actions may legitimately be automated.

This makes “what must the learner decide?” a more useful policy-authoring question than “how much code may the AI emit?” A worked example, full code, a trace or a generated test can be helpful or can bypass the objective depending on what the student is supposed to learn. The policy should be specified at the level of each objective, with examples of acceptable and unacceptable assistance. Teachers should be able to dry-run those examples before assigning the tool.

The CS/AI studies do not establish that conceptual understanding survives automatically when code production is abstracted away. They also do not establish that unrestricted manual coding is the only way to preserve it. Heelcode's contribution can be a way to test different allocations of work rather than a claim that a particular allocation is already proven.

## Suggested evaluation program

The current proposal compares adaptive assistance with unrestricted assistance. This tests the complete policy package. It will not isolate whether the helpful part is a refusal, an explanation of the rule, a scaffold, a different response mode, or additional time. Use that comparison for the broad program effect and a separate smaller mechanism study for response design.

A mechanism study can hold the assignment, generator, tool limits, maximum permissible assistance and review process constant while comparing:

- a concise boundary-only response;
- the same boundary plus an objective-specific reason and a fixed next step;
- the same boundary plus an adaptive, bounded sequence of next steps.

Randomize or counterbalance task/condition appropriately and avoid cross-condition contamination. Treat persistence/repetition as an observed trajectory or preplanned subgroup, not a posthoc misconduct label. Pre-register what “repeated” means using delivered answers rather than raw incoming counts. The reason for comparing a boundary-only response is to estimate the benefit/cost of teaching at that boundary; it is not an assertion that students should receive that experience by default in a production course.

The primary learning measure should be an AI-free task with the same underlying concept and unfamiliar surface form. Add a delayed task if feasible. Score reasoning, test design and error diagnosis when they are protected objectives; use blinded rubrics and report agreement. Include a separate transfer task with course-permitted assistance when the curriculum aims to teach professional use of AI. The two measures answer different questions and should not be merged into an opaque score.

Report the supported-task outcome and time alongside learning, rather than treating faster completion as failure or longer interaction as success. Measure perceived usefulness, burden, frustration, agency, trust and appeal resolution. System measures should include false restriction, false allowance, clarification rate, repeated unsuccessful hints and whether the model's hint was correct. The same policy can produce different educational experiences if the hints are unreliable.

For the classifier, hold out whole assignments and policy profiles. Test paraphrases and context changes, including prompts whose allowed status changes under another assignment policy. Random prompt splits can remain diagnostic but should not be the principal evidence for deployment. Calibrate probabilities on separate data; report risk/coverage for abstention and error costs by class. Do not derive student intent labels from prompt volume. Validate proxy constructs against the observable annotation codebook and make uncertainty explicit.

A larger field experiment should have enough power for the chosen learning outcome and should plan for missing data. The close studies show why complete-case samples and voluntary help-seeking subsets can differ greatly from headline enrollment. A pilot may establish feasibility, measure variance and detect severe usability problems; it generally cannot establish equivalence across groups or determine a universal optimal policy.

## Corrections and limits to carry into the final review

- **All source identities were validated.** No mismatched arXiv ID was found in the curated set. Validation does not turn preprints into peer-reviewed evidence.
- **Deployment total is not coded sample.** CodeAid's interaction total should not be described as 8,000 thematically analyzed interactions. The repository currently gives the total as an overview; any subsequent claim about analysis must name the smaller retained sample.
- **Dependent publications must not be double counted.** CodeHelp and the Sheese help-seeking paper analyze the same underlying deployment.
- **Headline randomization is not analyzed sample size.** Xiao randomizes 979 and analyzes 431 complete cases. Singh's posttest and matched samples are smaller than its initial participation counts.
- **Nonsignificance is not proof of no effect.** The cognitive-engagement, deferred-assistance and final-exam results qualify efficacy claims; they do not demonstrate that the methods never work.
- **Some internal reporting needs caution.** Cognitive-engagement recruitment and reported-test denominators differ; Xiao's final-exam means conflict between narrative and table. Avoid unsupported reconstructions or cherry-picked means.
- **Titles and dates changed.** Bastani is published in PNAS in 2025 with “without guardrails” in the title. The revised AIAS is published in 2025 under a different title from its 2024 arXiv version. CodeHelp's conference year is 2023 despite online publication in 2024.
- **The Bastani correction is not a findings retraction.** Its 2025 correction concerns an affiliation.
- **Access is documented.** Direct ACM/Wiley/PNAS endpoint failures were handled with primary copies when possible. The local prototypes were fully read. Some engineering sources remain abstract/architecture-level reviews. The separate prior-39 audit preserves abstract-only labels for Bassner, PyTutor and Kumar.
- **Repair source URLs when reusing them.** OpenHands' repository PDF URL needs `/file/`, not `/hash/`. The DeepSeek preview page moved; the raw official architecture document remained accessible at verification.
- **Metadata disagreement is recorded.** ModernBERT's PDF/arXiv author list includes Nathan Cooper, whom ACL metadata omits. Use the paper author list and record the discrepancy.
- **Do not interpret guardrail metrics as pedagogy.** CodeGuard's generic refusal training and high benchmark F1 do not answer whether a refusal teaches. Its abstract percentage claim requires the full-text metric context rather than repetition as a general learning result.

The original 39-reference audit additionally verifies all DOI/arXiv/web identities, corrects several author names and dates, and distinguishes fresh full-text verification from inherited source-profile numbers. Ahmed's direct/Socratic comparison concerns completion/time among 23 help-seekers per arm, not independent learning across all 185 participants. It cannot justify saying Socratic teaching fails to improve learning.
