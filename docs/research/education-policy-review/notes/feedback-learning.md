# Corrective feedback, errorful learning, scaffolding, and transfer

Research lane prepared 2026-10-08 for the Heelcode education-policy review. Companion machine-readable ledger: `../sources/feedback-learning.json`. These notes concern learning mechanisms; they do not establish the causal effects of a generative-AI refusal policy. All proposed Heelcode behavior below is an inference to test, unless explicitly identified as an empirical finding.

## Main judgment

A rejected request should ordinarily lead to a brief, intelligible boundary and a useful permitted learning opportunity. The strongest defensible position is not “always refuse,” “always explain,” or “always ask a Socratic question.” It is to preserve the assignment's learning target, select support that matches the student's demonstrated understanding, and check whether the student can subsequently do the target work independently.

Three different situations must remain distinct:

1. **A policy mismatch:** the student asks the harness to perform work the instructor has reserved for the student. This says little by itself about understanding or intent.
2. **A knowledge error:** the student gives an incorrect prediction, explanation, design, or program. This can be valuable diagnostic evidence.
3. **An interaction failure:** the student keeps asking because the permitted route is unclear, the system is inaccessible, its last explanation did not help, or the student is trying to circumvent a limit. Request count alone does not distinguish these possibilities.

The learning literature supports the value of informative feedback, appropriate assistance, active generation, and later retrieval. It does **not** validate a universal strike count, penalty schedule, cooldown length, “three prompts means cheating” inference, or optimal wording for an LLM refusal. Those are product and governance hypotheses, not established educational facts.

## What the evidence supports

### Feedback changes learning only through what the learner can use

Kluger and DeNisi's broad performance meta-analysis found a positive mean effect but more than one third of feedback effects were negative. Its populations and tasks extend beyond classrooms, so it is a warning against assuming that any feedback improves education, not a direct estimate for Heelcode. [Kluger & DeNisi (1996)](https://doi.org/10.1037/0033-2909.119.2.254)

Hattie and Timperley's framework separates feedback about the task, the process, self-regulation, and the person. It organizes useful feedback around the goal, current progress, and the next step. A learning-oriented refusal can use that structure: identify the skill the exercise protects, state what assistance is available, and offer one concrete next action. This is an application of their model rather than a tested refusal intervention. [Hattie & Timperley (2007)](https://doi.org/10.3102/003465430298487)

Shute's review argues for clear, specific, manageable, supportive feedback and stresses interactions with task difficulty and prior knowledge. It reports inconsistent timing results, and treats stronger guidance for struggling novices as potentially appropriate. An endlessly repeated “try again” is therefore a poor default when the student lacks the prerequisite idea. [Shute (2008), author-hosted article](https://myweb.fsu.edu/vshute/pdf/shute%202008_b.pdf)

The later educational-feedback meta-analysis of 435 studies reports an average effect of d = 0.48, with substantial heterogeneity and information content as a moderator. That number is not a predicted gain from adding explanatory refusals. Nor does “more information” imply that longer model messages are better: useful information and verbal volume are different design variables. [Wisniewski, Zierer, & Hattie (2020)](https://doi.org/10.3389/fpsyg.2019.03087)

**Heelcode inference:** Keep the boundary factual and task-specific. Avoid making the feedback about character (“you are lazy”), identity (“a good programmer would know”), or comparisons with classmates. Acknowledge the difficulty without turning the response into praise or moral judgment. Explanations should be short enough to act on; expansion can be learner-controlled.

### Assistance is a curriculum decision, not a moral reward

Koedinger and Aleven name the “assistance dilemma”: giving and withholding information can each support learning, depending on conditions. Their review explicitly describes the optimum as an open problem. It is not an argument for either unrestricted answers or permanent withholding. [Koedinger & Aleven (2007)](https://doi.org/10.1007/s10648-007-9049-0)

The particularly relevant counterexample is Corbett and Anderson's ACT Lisp tutor study: 40 paid undergraduates worked in four feedback conditions. Immediate correction produced the fastest training; the three supported conditions had comparable posttest accuracy. The authors distinguish learning to write programs from learning to debug and argue that simply relaxing feedback does not teach monitoring skills. The small, prepared sample and open-book posttests limit transfer to today's novice AI users. [Corbett & Anderson (2001), full article](https://pact.cs.cmu.edu/corbett/Corbett%26AndersonCHI2001.pdf)

**Heelcode inference:** What the harness may automate should depend on the current objective. If a lab targets recursion, explain peripheral syntax directly when allowed. If a lab targets error diagnosis, preserve the chance to locate an error and predict its consequence. “No solutions” is too coarse to describe the learning contract: some operations are the target skill; others are incidental friction.

### Worked examples and self-explanation can repair an impasse

Sweller and Cooper's five algebra experiments established an early worked-example result: later structurally matching problems were completed more rapidly with fewer errors. Their reported benefits were specific to matching problem structures, an early caution against assuming that an example automatically teaches a general transferable rule. [Sweller & Cooper (1985)](https://doi.org/10.1207/s1532690xci0201_3)

Chi and colleagues' original mechanics study associated stronger self-explanation with principled, less example-dependent problem solving; that observational comparison does not prove every prompted explanation causes better learning. The later circulatory-system study compared 14 prompted eighth graders with 10 controls and found greater learning in the prompted group, but it was small. [Chi et al. (1989)](https://doi.org/10.1207/s15516709cog1302_1); [Chi et al. (1994)](https://doi.org/10.1207/s15516709cog1803_3)

A meta-analysis of self-explanation prompts found g = 0.55 across 69 effects from 64 research reports. This supports focused prompts that ask learners to infer causal or conceptual relations, rather than requiring verbose narration of every action. It does not establish the validity of an LLM's scoring of those explanations. [Bisra et al. (2018)](https://doi.org/10.1007/s10648-018-9434-x)

Atkinson, Renkl, and Merrill's two experiments combined fading worked-out steps with prompts to identify underlying principles, improving near and far transfer. Their contrast matters: fading alone had not reliably supported far transfer. Renkl and Atkinson's companion review describes gradually moving from examples toward independent problems. [Atkinson et al. (2003)](https://doi.org/10.1037/0022-0663.95.4.774); [Renkl & Atkinson (2003)](https://doi.org/10.1207/S15326985EP3801_3)

Kalyuga and colleagues review the expertise reversal effect: guidance useful for inexperienced learners can become ineffective or harmful for more experienced learners. The inference for Heelcode is skill-specific adaptation, not a permanent novice/expert label derived from prompt count. [Kalyuga et al. (2003)](https://doi.org/10.1207/S15326985EP3801_4)

**Heelcode inference:** A scaffold menu can include a hint, a state trace, a conceptual explanation, a distinct worked example, or a partly completed analogous task. Increase instructional clarity after evidence that the previous support failed. Then fade support and ask for a fresh prediction or small independent implementation. The target assignment's disclosure boundary remains stable throughout.

### Productive failure is a designed learning sequence

Kapur's original study used 309 eleventh-grade science students in India, randomly grouped into triads and assigned to ill- or well-structured kinematics tasks. Students had already studied the topic; later performance favored the initially ill-structured condition despite weak initial solutions. This is a historical existence proof, not a generic finding that withholding new instruction improves every novice's learning. [Kapur (2008)](https://doi.org/10.1080/07370000802212669)

Kapur's later two randomized studies more directly compared problem-solving-before-instruction with instruction-before-problem-solving for a new math concept. The former improved conceptual understanding and transfer while both supported procedural knowledge. [Kapur (2014)](https://doi.org/10.1111/cogs.12107)

Loibl, Roll, and Rummel identify contrasting cases and instruction built on student solutions as consequential design features. The 2021 meta-analysis pooled 53 studies and 166 comparisons (g = 0.36 overall), with stronger results under higher design fidelity. It also found trends favoring instruction first for younger learners and domain-general skills. Math and physics dominate the evidence; moderator associations should not be read as randomized component effects. [Loibl et al. (2017)](https://doi.org/10.1007/s10648-016-9379-x); [Sinha & Kapur (2021)](https://doi.org/10.3102/00346543211019105)

**Heelcode inference:** A useful attempt can prepare a student to benefit from explanation. But “I will refuse until you struggle enough” is not productive failure. There must be a purposeful task, some relevant prior knowledge, bounded exploration, and consolidation that uses the student's actual reasoning. A policy engine should not claim that denial itself produced learning.

### Errors can help when they are corrected and connected

Metcalfe's review emphasizes errorful learning followed by corrective feedback, sometimes including reasoning about the error. It notes important population boundaries; the argument should not become an errorful-learning mandate for every learner. [Metcalfe (2017)](https://doi.org/10.1146/annurev-psych-010416-044022)

Kornell, Hays, and Bjork's six laboratory experiments found benefits from unsuccessful retrieval attempts followed by answers. Huelser and Metcalfe's two experiments qualify the story: generating errors benefited related word pairs, but not unrelated pairs, and learners did not recognize the benefit. Plausible generation matters more than merely accumulating failures. [Kornell et al. (2009)](https://doi.org/10.1037/a0015729); [Huelser & Metcalfe (2012)](https://doi.org/10.3758/s13421-011-0167-z)

Pashler and colleagues' vocabulary experiment (N = 258) found that supplying the answer after an incorrect response improved week-later retention. This is a useful counterweight to a pure “never provide answers” teaching ideology, while the task is much simpler than programming. [Pashler et al. (2005)](https://doi.org/10.1037/0278-7393.31.1.3)

Keith and Frese's meta-analysis of 24 error-management training studies found advantages especially for posttraining transfer. It combines active exploration with encouragement to learn from errors; workplace training is an adjacent rather than identical setting. [Keith & Frese (2008)](https://doi.org/10.1037/0021-9010.93.1.59)

**Heelcode inference:** A wrong explanation is often a better basis for teaching than a broad “I don't get it.” Invite a small prediction, correct a specific misconception, and make the consequence visible. Do not deliberately supply unlabeled false code or facts. Do not classify ordinary conceptual mistakes as integrity incidents.

### Evaluate independent retention and transfer, not conversational completion

Roediger and Karpicke's two prose-learning experiments showed that restudy could look better on an immediate test while retrieval practice improved delayed retention. Butler's four experiments extended advantages to new inferential questions after one week. These tasks do not guarantee transfer to debugging or software design. [Roediger & Karpicke (2006)](https://doi.org/10.1111/j.1467-9280.2006.01693.x); [Butler (2010)](https://doi.org/10.1037/a0019902)

The classroom meta-analysis by Yang and colleagues integrates 222 independent studies and 48,478 students, with a pooled quizzing advantage (g = 0.499) and multiple moderators including feedback and format. Low-stakes retrieval opportunities thus have broader classroom support than an isolated laboratory finding, but they are not evidence for high-stakes interrogation after a refusal. [Yang et al. (2021)](https://doi.org/10.1037/bul0000309)

There is directly relevant contrary evidence: van Gog and colleagues' four experiments compared testing after worked examples with continued example study. Across varied problem-solving tests, two populations, and different domains, they found no testing advantage on delayed performance. Independent checks remain important as **measurements**, but their benefit as **instruction** cannot be assumed for all complex problem-solving skills. A null result in these designs is not proof that retrieval never helps programming. [van Gog et al. (2015)](https://doi.org/10.1007/s10648-015-9297-3)

**Heelcode inference:** After teaching, use a short fresh task without the answer visible. Assess delayed performance on instructor-defined target skills, including explanation, prediction, debugging, and near/structural transfer. Faster submission, fewer refusals, longer conversations, student satisfaction, and model-generated correct code are insufficient evidence of student learning.

## Response patterns for Heelcode

The following are proposed examples, not validated scripts. Assume an instructor policy that reserves assignment implementation for students while allowing explanations, diagnostics, and distinct examples. Actual permissions must be checked against the course policy; an example can leak a solution if it preserves the assignment's essential algorithm.

| Situation | Proposed response | Learning action |
|---|---|---|
| First request for the full lab solution | “This lab asks you to implement the search procedure yourself, so I can't write the full function. I can help with the loop invariant or trace your draft. What should be true about the remaining search interval after each step?” | One concrete goal and a choice of permitted support; no accusation. |
| The same solution request is paraphrased | “The implementation limit still applies. We can continue with a trace, a hint, or feedback on your attempt. Choose the part that is blocking you.” | Stable boundary; avoid a longer moral lecture or extra solution disclosure. |
| Student keeps answering a trace question incorrectly | “The key distinction is that the upper bound is excluded. For the interval [2, 5), the candidate indices are 2, 3, and 4. Try the smaller interval [1, 3): which indices remain?” | Correct the observed misconception; reduce task complexity before asking again. |
| Student does not know a prerequisite | “Let's establish the prerequisite first. A loop invariant is a statement that stays true before and after each iteration. Here is a small counting example. Explain why its condition survives one step, then we'll return to your search.” | Instruction before repeated unsuccessful questioning. |
| Student identifies the right concept after a hint | “You identified that the interval must shrink. Now predict the next interval for this different input before running the code.” | Fade support and test the idea on a fresh case. |
| Student wants the harness to fix everything | “I can help you isolate one failure. Run the smallest case that breaks and share the expected output, actual output, and your prediction of the cause.” | Teach debugging explicitly; ask for a compact diagnostic artifact. |
| Student sends a high volume of equivalent blocked requests | “These requests are reaching the same limit. The available help is still a hint, a concept explanation, or feedback on your code. Select one to continue.” | Concise stable guidance; a separate transparent operational control may govern request volume. |
| Student says the scaffolding is unhelpful | “That explanation didn't resolve the difficulty. We can use a visual trace or a distinct worked example. Here is the trace route; pause at the first state that differs from your expectation.” | Change representation and diagnose; do not assume unwillingness. |

Refusal text should not demand ritual compliance. A copied “I understand the policy” statement is not evidence of conceptual mastery. Similarly, asking for any code attempt can invite meaningless work. The requested artifact should be small, relevant to the learning target, accessible, and useful to the next teaching step.

## Adapting after repetition without rewarding circumvention

Treat **boundary state** and **teaching state** separately. The former records what the course allows, the protected skill, the task, policy provenance, and cumulative disclosure. The latter records observed predictions, misconceptions, independent work, offered scaffolds, and whether those scaffolds helped. This is a design proposal: the studies above do not prescribe this architecture.

Repeated evidence of the same misconception can justify a different explanation, a smaller task, or a more explicit analogous example. Repetition of the same blocked request does not justify increasing access to the prohibited implementation. Conversely, repetition should not automatically reduce access to permitted teaching. A student may need more support precisely because earlier help failed.

Avoid an unvalidated escalation ladder such as “first rejection gets a hint; second rejection gets a warning; third rejection gets a suspension.” Instead, consider a short first explanation, concise reminders for equivalent requests, and instructional adaptation when the student supplies new learning evidence. Any rate control should have a clear operational purpose and be evaluated separately from educational interventions. Do not label a rate limit “productive struggle.”

Repeated small hints can cumulatively reconstruct a solution. Enforcing only per-message limits could make persistence the path to greater disclosure. Review the cumulative assistance against the protected skill, while still allowing genuinely distinct explanations and examples. This is a policy-design inference, not an experimental result from the reviewed literature.

## Evaluation suggestions and unresolved questions

Compare a concise boundary plus support menu with a concise boundary plus a target-specific diagnostic question, while keeping the prohibited content identical. For students who remain stuck, compare a different representation with a distinct worked example followed by fading. In both cases, the primary outcome should be independent delayed performance on protected skills; immediate task progress and burden are useful secondary outcomes.

Predefine what counts as progress: a correct prediction on a new case, a corrected misconception in the student's own explanation, successful error localization, or independent implementation of a relevant subtask. Measure false rejections, access burden, abandonment, unhelpful repetition, answer reconstruction through hints, and instructor corrections. Separate the effect of the boundary from the effect of tutoring by holding one constant when evaluating the other.

Open questions include whether diagnostic prompts feel supportive or punitive; how to preserve authentic debugging in a code-generating environment; how to detect cumulative solution leakage; when student choice improves learning; how much help is appropriate for different skills; and whether benefits persist when the tutor is absent. The feedback and productive-failure literatures motivate these questions but do not settle them.

## Citation and verification cautions for the final review

- Use publication years, not web ingestion dates. Wisniewski et al. is **2020** despite `2019` in the DOI. Loibl et al. is the **2017** journal article despite online publication in 2016. Metcalfe is **2017** despite the 2016 advance manuscript filename.
- Cite Shute's final **2008** journal article, not the similar 2007 ETS report. The author-hosted final PDF is `shute%202008_b.pdf`.
- Original Kluger and DeNisi reports 607 effects, d = 0.41, and over one third negative. Hattie and Timperley's summary uses a different restricted effect set; do not mix the denominators or percentages.
- Report Sinha and Kapur's 53 studies / 166 comparisons accurately. Their overall g = 0.36 is not an effect size for refusing prompts. Avoid treating their publication-bias-adjusted g = 0.87 as the headline estimate.
- Distinguish the early Kapur (2008) problem-structuredness experiment from Kapur (2014) instruction-order experiments.
- Meta-analytic moderator contrasts are not randomized evidence that changing a single feature will cause that effect in Heelcode.
- Self-explanation, tutoring, and retrieval evidence does not validate automatic inference of student motive, mastery, or misconduct from conversational traces.
- Abstract-only verification is marked in the JSON. No effect sizes have been inferred or invented for inaccessible studies.

## Verified keys

`kluger1996`, `hattie2007`, `shute2008`, `wisniewski2020`, `corbett2001`, `koedinger2007`, `sweller1985`, `chi1989`, `chi1994`, `atkinson2003`, `renkl2003`, `kalyuga2003`, `bisra2018`, `kapur2008`, `kapur2014`, `sinha2021`, `loibl2017`, `metcalfe2017`, `kornell2009`, `huelser2012`, `pashler2005`, `roediger2006`, `butler2010`, `yang2021`, `vangog2015`, `keith2008`.
