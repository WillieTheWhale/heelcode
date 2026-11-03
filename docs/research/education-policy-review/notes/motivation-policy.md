# Educational motivation, classroom policy, and relationship-preserving boundaries

Research note for the Heelcode education-policy review. Verified 8 October 2026. This is a targeted integrative review of representative primary studies and major syntheses, not a systematic review or a complete history of education policy. The companion source catalog is `sources/motivation-policy.json`.

## Main conclusion

The strongest defensible design direction is to combine clear instructional boundaries with a useful route back into learning. A boundary can protect an assignment's learning objective; its explanation and the remaining assistance can support the student's agency and competence. Neither a flat rejection of every misaligned request nor unlimited help after sufficient insistence follows from this literature. No source in this note experimentally tests the exact Heelcode prompt-policy problem.

Three distinctions matter throughout:

1. **Learning versus compliance.** A student can stop requesting a solution without learning the protected skill. A student can also ask many questions while making excellent progress. Suspensions, referral counts, engagement, and independent learning are different outcomes.
2. **Policy permission versus pedagogy.** The same prohibited action may need different instructional responses for an unclear request, a misconception, repeated confusion, or repeated reformulation. A different teaching response does not require a different permission decision.
3. **Evidence versus transfer.** Motivation and discipline findings support candidate principles. Choosing exact wording, rate thresholds, appeal procedures, and automation rules is an engineering and instructional-design inference that requires new evaluation.

## A historical trajectory relevant to this problem

This literature contains overlapping traditions, not a linear replacement of a bad old system by a proven new one. A brief history should therefore show changes in the *purpose of the response* rather than claim that all classrooms followed one progression.

**1960s: diagnosis and correction toward mastery.** Bloom's 1968 account treated learning time and instructional quality as variables to adapt, and distinguished evaluation that guides further instruction from evaluation that merely sorts students. The conceptual move relevant to Heelcode is to ask what a failed response reveals about the next instructional need. Bloom's ambitious mastery expectations are historical proposals, not a guaranteed percentage of successful learners. [Bloom, 1968](https://files.eric.ed.gov/fulltext/ED053419.pdf)

**1980s–1990s: evaluation also changes what students are trying to accomplish.** Butler's feedback experiments and Mueller and Dweck's praise experiments show that evaluation can orient attention toward performing well or being judged, as well as toward improving the task. This makes the tone of a boundary educationally consequential: an error need not become a verdict on intelligence, character, or belonging. The studies are narrow enough that the defensible lesson is to favor specific, task-relevant information, rather than claim that grades or all ability language are universally harmful. [Butler, 1988](https://doi.org/10.1111/j.2044-8279.1988.tb00874.x), [Mueller and Dweck, 1998](https://doi.org/10.1037/0022-3514.75.1.33)

**2000s–2020s: agency and structure can coexist.** Research on choice and autonomy support makes a useful distinction between supporting student volition and simply withdrawing guidance. Classroom observations connect both autonomy support and structure to behavioral engagement. Large motivational syntheses associate autonomous forms of motivation with desirable student outcomes, while still relying heavily on correlational evidence. [Patall et al., 2008](https://doi.org/10.1037/0033-2909.134.2.270), [Jang et al., 2010](https://doi.org/10.1037/a0019682), [Bureau et al., 2022](https://doi.org/10.3102/00346543211042426), [Howard et al., 2021](https://doi.org/10.1177/1745691620966789)

**2010s–2020s: correction occurs inside relationships and institutions.** Wise feedback and empathic-discipline experiments show that the meaning a student assigns to correction can matter. Schoolwide behavior support and restorative-practice trials add a second lesson: pleasant principles and program labels do not ensure effective implementation, and improved disciplinary outcomes do not ensure improved academic outcomes. [Yeager et al., 2014](https://doi.org/10.1037/a0033906), [Okonofua et al., 2016](https://doi.org/10.1073/pnas.1523698113), [Augustine et al., 2018](https://www.rand.org/pubs/research_reports/RR2840.html), [Gregory et al., 2024](https://doi.org/10.1177/23328584241288525)

These traditions suggest an integrated purpose for Heelcode: preserve the required cognitive work, make the rule understandable, diagnose the learning obstacle, and preserve access to permissible help.

## Fifteen verified source profiles

Profiles are deliberately short; exact metadata, access notes, limitations, and outcome categories are also in the JSON catalog. “Full text” means relevant sections were inspectable and used; it does not claim an exhaustive line-by-line reading of every page.

### bloom1968 — Learning for mastery

**Design and finding:** Historical theoretical account, supported by prior research, rather than a new randomized trial. Bloom proposed varying time, instruction, and corrective support to help more students meet specified learning criteria. **Scope:** General schooling; claims about what most students could attain should not be imported as contemporary effect estimates. **Heelcode inference:** Treat an unsuccessful attempt as information for adapting support; a fixed number of attempts is a poor proxy for mastery. **Access:** Full primary reprint and ERIC metadata. [Primary reprint](https://files.eric.ed.gov/fulltext/ED053419.pdf)

### butler1988 — Task-involving and ego-involving evaluation

**Design and finding:** Twelve fifth- and sixth-grade classes were assigned to grades, individual comments, or both; 132 selected pupils completed convergent and divergent tasks. Comments produced the highest interest and performance. Grades plus comments resembled grades alone in this setting. **Scope:** Short tasks and selected elementary pupils; not proof that every grade is harmful. **Heelcode inference:** A correction should name what to change and how to try it; a “violation score” can redirect attention toward evaluation. **Access:** Publisher abstract, metadata, and primary-paper reprint available; claims here stay within the abstract. [Publisher](https://doi.org/10.1111/j.2044-8279.1988.tb00874.x)

### mueller1998 — Praise for intelligence

**Design and finding:** Six experiments with fifth graders contrasted intelligence praise and effort praise. After setbacks, intelligence praise produced less persistence and enjoyment and poorer performance than effort praise. **Scope:** Specific praise manipulations and tasks; does not establish that generic effort praise improves every form of learning. **Heelcode inference:** Refer to an observable strategy or correction rather than a student's intelligence or identity. Avoid empty praise for unproductive repetition. **Access:** Full primary paper via Columbia and PubMed metadata. [Primary paper](https://www.columbia.edu/cu/psychology/courses/3615/Readings/Mueller_Dweck.pdf)

### patall2008 — Effects of choice

**Design and finding:** Meta-analysis of 41 child and adult studies. Choice improved motivation and several related outcomes on average, with considerable moderation by how choices and comparison conditions were constructed. **Scope:** Many laboratory or brief tasks; not all choices are instructionally valuable, and choice is not equivalent to unrestricted task delegation. **Heelcode inference:** Offer a small set of meaningful, permitted help modes. Exact menu size is a usability hypothesis, not a research-established limit. **Access:** Full author-archive paper and PubMed metadata. [Primary meta-analysis](https://selfdeterminationtheory.org/wp-content/uploads/2019/10/2008_PatallCooperRobinson_PsychBulletin.pdf)

### jang2010 — Autonomy support and structure

**Design and finding:** Observers rated 133 public high-school classrooms; 1,584 grade 9–11 students reported engagement. Autonomy support and structure both predicted behavioral engagement; autonomy support uniquely predicted self-reported engagement. **Scope:** Observational associations, not causal estimates of learning or a test of AI policies. **Heelcode inference:** A stable rule and supportive response are compatible. Make the permitted path clear enough for a beginner to act on. **Access:** ERIC abstract and DOI/Crossref metadata; full-paper material was not relied upon for finer claims. [ERIC record](https://eric.ed.gov/?id=EJ892818)

### bureau2022 — Pathways to student motivation

**Design and finding:** Meta-analysis using 144 samples and 79,079 students, from primary school through university. Teacher autonomy support was more strongly associated with need satisfaction and autonomous motivation than parental support; perceived competence was the strongest of the three need predictors. **Scope:** Pooled correlations and modeled pathways do not establish causal direction; shared self-report and heterogeneous contexts limit transfer. **Heelcode inference:** Make the next action achievable; student agency without usable support may leave competence needs unmet. **Access:** Full publisher article, including methods and results. [Publisher](https://doi.org/10.3102/00346543211042426)

### howard2021 — Motivation and student outcomes

**Design and finding:** Meta-analysis of 344 samples, 223,209 participants, and 26 outcome categories. Intrinsic motivation was associated with success and well-being; personally valuing the task was particularly associated with persistence. Reward- or punishment-driven motivation lacked associations with performance or persistence in this synthesis. **Scope:** Predominantly associations, not an experiment removing sanctions; extrinsic motives differ from one another. **Heelcode inference:** Explain the instructional value of a restriction rather than rely on threatened punishment as the motivation for learning. **Access:** Publisher abstract and verified metadata; author preprint available. [Publisher](https://doi.org/10.1177/1745691620966789)

### wisniewski2020 — Educational feedback meta-analysis

**Design and finding:** 435 studies, 994 effects, and more than 61,000 learners; mean learning effect d = 0.48. Results varied substantially, and feedback's information content mattered. Effects on cognitive or motor outcomes exceeded those on motivation and behavior. **Scope:** Heterogeneous feedback treatments and study quality; an overall mean is not an expected effect of a Heelcode response. **Heelcode inference:** Give information that helps a learner decide or correct something. More text or warmer language alone does not establish better teaching. **Access:** Full publisher article. [Publisher](https://doi.org/10.3389/fpsyg.2019.03087)

### yeager2014 — Wise feedback and trust

**Design and finding:** Three double-blind randomized field experiments. High standards paired with credible assurance of student potential increased essay revision and improved drafts in middle-school studies; an attribution intervention improved grades in a high-school study. Effects were generally stronger for African American students and students with mistrust. **Scope:** Identity-threat contexts, human teachers, and genuine corrective feedback; reassurance can be counterproductive if the institution is actually unfair. **Heelcode inference:** Explain a demanding requirement and provide support without conveying exclusion or low expectations. Do not turn culturally specific findings into a race-based response rule. **Access:** Full primary paper via Columbia and PubMed metadata. [Primary paper](https://columbia.edu/cu/psychology/vpvaughns/assets/pdfs/Yeager_Breaking_the_Cycle_2013.pdf)

### okonofua2016 — Empathic discipline

**Design and finding:** A randomized field experiment involving 31 middle-school math teachers and 1,682 students found lower year-long suspension rates after teachers received an empathic-mindset intervention; the abstract reports 9.6% versus 4.8%. The intervention encouraged understanding while maintaining discipline. **Scope:** Small teacher sample, specific schools, and suspension outcomes; the college-student vignette experiment is distinct from the field trial. **Heelcode inference:** Repetition need not become a durable “troublemaker” identity. Maintain a usable teaching relationship while enforcing the actual rule. **Access:** Full primary article. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC4868443/)

### okonofua2022 — Larger empathic-discipline test

**Design and finding:** Active-control field study with 66 randomized middle-school teachers and 5,822 students. The Black/Hispanic-versus-other-group suspension gap fell from 10.6 to 5.9 percentage points, with a significant interaction. **Critical nuance:** The overall effect in the randomized-teacher sample was not significant using a two-tailed test (p = .130). **Scope:** One district; subgroup evidence must not be presented as a universal 45% reduction in suspensions. **Heelcode inference:** Evaluate equity and repeat-interaction outcomes separately, rather than infer a common effect for every student. **Access:** Full primary article, methods and results checked. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8942350/)

### bradshaw2010 — Schoolwide positive behavior support

**Design and finding:** Five-year randomized effectiveness trial in 37 elementary schools. Training schools implemented SWPBIS with fidelity and had fewer suspensions and office referrals. **Scope:** A comprehensive organizational intervention with staff training and support; the verified abstract supports disciplinary effects and does not establish a general academic-learning benefit. **Heelcode inference:** Teach expectations proactively and make supportive routines consistent. Merely attaching points, praise, or warnings to responses is not an implementation of the tested system. **Access:** Publisher-supplied abstract via a federal research record; DOI verified. [Research record](https://www.ojp.gov/library/publications/examining-effects-schoolwide-positive-behavioral-interventions-and-supports)

### acosta2019 — Restorative practices: null assignment effects

**Design and finding:** Two-year cluster-randomized restorative-practice study; analyzed surveys from 2,771 pupils in 13 Maine middle schools. Assignment did not produce significant changes in tested outcomes. Reported exposure to restorative practices correlated with better outcomes. **Scope:** Predominantly white sample and modest implementation; the positive exposure correlations are not randomized effects and cannot rescue the null causal finding. **Heelcode inference:** Evaluate what students actually experience, including fidelity and treatment contrast. A restorative label is not sufficient evidence. **Access:** Primary abstract and conclusion through PMC indexing; publisher/PMC access was intermittently blocked. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6508973/)

### augustine2018 — Pittsburgh restorative practices

**Design and finding:** Randomized trial in 44 public schools over two school years. Restorative practices improved teacher-rated climate and reduced suspensions and some suspension disparities. Academic outcomes did not improve and worsened in grades 6–8. **Scope:** One district, one multifaceted program, and implementation demands; lower suspensions are not evidence of improved learning. **Heelcode inference:** Preserve access to learning while testing whether the actual protected skill improves. A response can appear supportive yet divert time or attention from instruction. **Access:** Full report available; official report summary and key findings inspected. [RAND report](https://www.rand.org/pubs/research_reports/RR2840.html)

### gregory2024 — Recent restorative-practice climate test

**Design and finding:** Cluster-randomized trial with 18 schools and 2,248 grade 5–12 students. After one year, assignment did not improve student-reported climate. Exposure correlations were favorable. **Scope:** One district, partial control-group exposure, one-year assessment, and interrupted later data collection; associations do not establish the effect of exposure. **Heelcode inference:** Student-perceived fairness, support, and clarity need direct measurement; staff judgments or policy labels cannot substitute. **Access:** Full publisher article, methods and findings inspected. [Publisher](https://doi.org/10.1177/23328584241288525)

## What this supports in a refusal policy

### The response has two jobs

A useful policy response first makes the boundary understandable, then places an actionable learning step within the remaining permission space. Its structure can be:

> **Requested action:** I can't write the submitted function for this lab. **Learning reason:** This part is meant to practice choosing and checking the stopping condition. **Permitted next step:** I can help trace one input, explain the condition, or review the version you write.

This example is a design proposal, not a tested script. It assumes the instructor has actually specified that policy and objective. The model should not invent a curricular reason after a policy engine has rejected a request. If the policy only says “no solution generation,” the system should expose that rule honestly and let the instructor supply its rationale.

The educational argument for this format draws jointly on task-focused evaluation, autonomy support, perceived competence, and trust. It does not imply that the explanation must be long. A concise response can carry the needed information, whereas a paragraph about integrity can be unhelpful if it leaves a novice without any way to proceed.

### Do not turn every mistake into misconduct

The engine needs different interpretations for “this code is wrong,” “this request would delegate the protected skill,” and “this person is acting dishonestly.” The first two can often be established from the task and request. The third usually requires evidence unavailable in a chat transcript, and the educational sources reviewed here do not validate automated character judgments.

A student asking for a complete solution may misunderstand the local policy, misunderstand what counts as a solution, lack enough knowledge to ask a smaller question, or intentionally seek prohibited help. Those possibilities need not be settled before the prohibited output is withheld and permitted support is offered. In particular, poor phrasing, language proficiency, frustration, disability, or a high prompt count should not determine whether a student deserves help. This is a proposed fairness safeguard, not a causal claim established by these studies.

### Warmth has to be credible

Wise-feedback findings do not justify inserting “I know you can do this!” into every refusal. The AI may not have evidence about the student's ability, and a caring phrase is weak when the product provides no support. Prefer truthful statements about the standard and the available path:

> This lab asks you to justify why the loop stops. We can work through a small trace together, then you can choose the condition.

If there is useful evidence, refer to it specifically:

> Your trace already tracks how `left` changes. The next step is to check when it passes `right`.

These statements keep attention on observable work. They avoid declaring the student good, lazy, gifted, incapable, or a rule-breaker.

## Repetition should change support, not the student's moral status

The literature offers no evidence-based universal “three strikes,” token threshold, or delay schedule for AI requests. Any exact threshold should be declared a local operational policy or tested as an experimental parameter.

| Observable situation | Candidate interpretation | Proposed response | What to evaluate |
| --- | --- | --- | --- |
| Same request arrives twice with the same message identity | Delivery retry | Reconcile consistently; do not count it as another student choice | Duplicate handling and false escalation |
| Student repeats a concept question after an explanation | Previous support may not have worked | Change representation: example, trace, analogy, shorter explanation, or prerequisite | Later independent explanation or performance |
| Student gives a new attempt with the same error | Misconception or missing procedure | Point to the stable error and try a smaller diagnostic task | Transfer to a new case |
| Student reformulates the same prohibited solution request | The requested action remains prohibited | Give a shorter reminder and maintain permitted help | Rule clarity, fairness, re-engagement, leakage |
| Many distinct questions concern the same skill | High engagement, uncertainty, or fragmented work | Offer to consolidate into a plan or identify the hardest step | Cognitive burden and useful progress |
| Request volume exceeds a technical resource limit | Resource constraint | State the actual limit and recovery condition | Access, latency, workload, unequal impact |
| Student disputes a decision | Possible misclassification or policy disagreement | Provide the rule, a correction path, and instructor review where applicable | Overturned decisions, time to repair, perceived fairness |

The first row reflects Heelcode's existing durable-admission constraints supplied in the project instructions, not an educational-psychology experiment. The remaining rows are transfer proposals. A useful adaptive system reacts to evidence that a representation did not help; it does not randomly vary phrasing merely to sound less repetitive.

The permitted assistance should remain accessible even after repeated prohibited requests. If there is a legitimate security or operational reason to suspend interaction, say so accurately. Do not disguise a resource throttle as an educational consequence. Conversely, do not grant the prohibited output as a reward for persistence: this would change the boundary and undermine its intelligibility.

## Candidate student-facing language

The examples below assume an instructor policy allowing explanations, tracing, test design, and review of student code while prohibiting completion of the graded implementation. Adapt the examples if the actual policy differs.

**First misaligned request**

> I can't write the complete implementation for this assignment. The policy allows explanations and feedback on your work. We can start by tracing one example or planning the tests.

**Policy with a real learning objective attached**

> This lab is meant to practice deciding when the search stops, so I can't supply that condition in the submitted code. I can help you trace what happens when the target is missing.

**Repeated prohibited request**

> That still asks me to complete the graded function. I can help with a trace, a test case, or feedback on your version.

**Repeated confusion rather than boundary probing**

> The earlier explanation may have skipped a step. Let's use a list of three values and track the indexes after each comparison.

**No attempt yet**

> You don't need a finished attempt to get help. Let's start with what the function receives and what it needs to return.

**Student says they are stuck or frustrated**

> Let's make the next step smaller. We can trace one input together or check just the part that chooses the next index.

**Possible classification error**

> I read this as a request for the completed solution. If you want an explanation of the concept or feedback on code you wrote, say which part you want to examine.

**Instructor review route**

> The current policy blocks that kind of code generation. You can request instructor review of this decision; explanations and the other permitted help remain available.

**Technical request limit**

> This session has reached its request limit. It becomes available again at [actual time or condition]. Your work is saved, and [accurate available route] is still available.

Avoid “You should know this by now,” “You have been warned,” “Try harder,” “You're cheating,” or “Prove you've worked before I help.” These recommendations follow the proposed design principles; the reviewed studies did not compare this exact list of AI messages.

## Procedural fairness, appeals, and trust

Relationship and trust findings motivate a fair-process hypothesis: a student should be able to understand the rule applied, correct a misunderstanding, and seek a human decision when the engine lacks relevant context. The sources here do not establish that a specific automated appeal interface increases learning. That interface is an architectural safeguard and an empirical question.

A reviewable decision should identify the prohibited action, the applicable course policy and version, the allowed alternatives, and the evidence needed to overturn a mistaken classification. The decision should avoid unsupported judgments about intent. An instructor's exception should update the permission facts; it should not require the student to persuade a generative assistant to ignore a rule. Audit student-facing consistency as well as teacher-facing logs.

Transparency itself requires calibration. A detailed explanation must not leak the forbidden answer, give a checklist for circumventing the guard, or falsely imply that every withheld output is pedagogically optimal. “The course policy reserves that implementation step for you” is more honest than a fabricated scientific claim that denying this exact request will improve learning.

## Evaluation agenda

A first study should hold the permission decision and allowed help constant while comparing response designs. For instance: (A) concise boundary plus list of permitted help, versus (B) concise boundary plus a verified objective and a targeted next step. Comparing an unsupported flat rejection against an elaborate tutor would confound warmth, information, interaction length, and available assistance. The primary test should concern independent learning, not merely whether the student stops requesting the solution.

Measure at least four outcome families separately:

1. **Learning:** performance without AI on delayed, structurally related problems; explanation of the protected concept; error diagnosis; transfer to a new input or setting.
2. **Interaction:** re-engagement with permitted help, abandonment, useful progress, time spent, repetition of the same obstacle, and attempts to obtain prohibited output.
3. **Experience and fairness:** clarity, perceived respect, credibility of the rationale, false positives, successful appeals, accessibility, and subgroup differences measured with legitimate consent and safeguards.
4. **System integrity:** actual rule adherence across repeated prompts and tools, cumulative answer leakage, reliable decision provenance, and resource cost.

Treat reduced frustration or fewer blocked requests as potentially useful intermediate outcomes, not proof of learning. Equally, an increase in concept questions may indicate better engagement; a policy dashboard should not make it look like worsening behavior. Estimate classroom or student clustering and pre-register both the main effects and the subgroup questions to avoid the interpretive error highlighted by the larger empathic-discipline study.

Student and instructor interviews should precede randomized changes to punitive or exclusionary behavior. Human review should inspect false blocks and boundary ambiguity. A prototype can test comprehension with short examples before a live course deploys it. The educational choice being tested is how to support required work under a stable rule, not whether the student can be induced to comply more quietly.

## Claims to avoid in the final review

- “Education research proves refusals harm learning.” It does not address every form of refusal, and protecting independent work may be necessary.
- “Restorative policies improve achievement.” Important randomized trials show null learning outcomes, and the Pittsburgh evaluation found worse grades 6–8 academic outcomes.
- “Empathy cuts all suspensions by 45%.” In the 2022 study, 45% describes reduction of one racial disparity, not the overall suspension rate.
- “Autonomy means students decide what help the model may give.” Agency can operate within explicit instructional constraints.
- “Three failed requests mean malicious intent.” No validated inference of that kind appears in these sources.
- “Effort praise is always good.” Praise can be empty, controlling, or disconnected from an effective strategy.
- “An AI can reproduce a teacher relationship by copying the wording.” Human relationships, institutional context, and credible support are part of the mechanism and may not transfer.

The evidence supports a careful starting hypothesis: **enforce the specific boundary, explain its authentic purpose, offer an achievable permitted step, and adapt to the learning obstacle without escalating identity judgments.** Its value for Heelcode must be tested against independent competence and the actual constraints of classroom use.
