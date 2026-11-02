# Mapping education evidence to the HeelCode policy engine

Prepared 8 October 2026. This note is a repository-grounded design contribution to the literature review. It does not claim that the proposed controller has been implemented or that its teaching actions have established causal effectiveness in HeelCode. Educational efficacy claims must be supplied by the separately verified literature review. No runtime code was changed.

## Main design conclusion

Keep admission authority deterministic and instructor-owned, but make the student-facing consequence of a denial a transparent, bounded learning interaction. A prohibited request can remain unadmitted while a different, explicitly authorized scaffold is offered. Repeated requests should alter the support strategy when useful, without weakening the instructor's boundary, guessing misconduct, or escalating punishment. A traffic limit should explain capacity and retry timing; a learning intervention should explain the learning objective and a feasible next action. These are different mechanisms and need different state, messages, and evaluation.

The useful question is not only “What category is this prompt?” It is “For this objective, in this task phase, with the assistance already delivered, what help can this harness safely offer next?” A prompt-only gate cannot answer that question reliably.

## What the repository actually implements

The September research plan, `docs/research/heelcode-educational-agent-study.md`, describes an intended full-agent harness with objective-specific policies, contextual teaching actions, three enforcement boundaries, appeal, and independent transfer outcomes. The code in `packages/policy-engine` is a narrower Java research prototype. The distinction should remain explicit in the paper and presentation.

| Area | Implemented evidence | Proposed extension; not implemented |
| --- | --- | --- |
| Policy vocabulary | Ten activity types: concept, hint, debug, test design, runnable test code, pseudocode, implementation, full solution, writeup, logistics. Every assignment scope covers each exactly once with allow/deny/clarify, optional attempt requirement, and source quotes. `Policy.java:7–26,28–66`. | Learning objectives, task phases, objective-specific assistance ceilings, approved response strategies, resource/file/tool constraints, accessibility alternatives, instructor examples, and exception/appeal workflow. |
| Admission | Model extracts activities plus `hasAttempt`, `unclear`, and `dishonest`; deterministic `Classifier.decide` prioritizes explicit deception, prohibited activity, ambiguity, unknown permission, and missing required attempt. `Classifier.java:7–31,33–94`. | An evidence-grounded controller chooses a teaching response under the hard admission decision; richer learner-evidence categories and uncertainty/abstention behavior. |
| Student feedback | Fixed strings; blocked bridge requests return the decision feedback. The TUI plugin throws an error and shows a toast. `Classifier.java:43–93`; `Bridge.java:108–124`; `script/tui-plugin.ts:49–69`. | Durable policy-message UI with one bounded next step, visible cited rule/objective, selectable allowed help modes, correction/appeal, and no accusatory student label. |
| Context | Durable local session stores admission turns; extraction sees last six prompts and decision labels. The session has a 200-turn research limit. `Workspace.java:22–34,123–161,173–203`. | Explicit objective-state and delivered-assistance ledger; provenance of relevant attempt evidence; pedagogical repetition state separated from technical retries. |
| Replay and concurrency | Request ID plus exact prompt equality deduplicates within a policy session; scope/digest change requires a new session. Per-session lock refuses concurrent checks. `Workspace.java:79–138`. | Replay of the entire persisted teaching response and state transition, authenticated policy updates, dedicated appeal IDs, and clearly specified migration behavior. |
| Inference boundary | The explicit bridge refuses inference after denied/clarifying admission; saves a pending marker before allowed inference; does not automatically retry uncertain provider outcomes; replays saved definitive results. `Bridge.java:55–174`. | Separate bounded scaffold generation contract; integrated guarding of all supported entrypoints rather than opt-in routing. |
| Tools/output | Bridge denies all tools, checks for unexpected tool-use events, buffers text until completion, and withholds output if active policy changed. System instructions tell the answer model not to widen the request. `Bridge.java:149–174,235–268,275–329`. | Semantic output-release verification and tool/action mediation with objective-specific bounds and cumulative assistance accounting. |
| Deployment assurance | README explicitly says local policies can be replaced, SHA-256 is drift detection rather than authentication, raw run/TUI can bypass the bridge, and the plugin is an opt-in text-only demo. | Trusted policy activation and enforced runtime boundary for a managed course deployment; no claim to prevent use of outside AI. |
| Learning evidence | Saved synthetic/offline classifier comparisons and limited live bridge/session tests; research plan proposes AI-free transfer. | A preregistered study distinguishing assisted completion, independent immediate transfer, delayed retention/transfer, explanation quality, friction, and fairness. |

The existing prototype already has useful foundations: source-supported rule drafts, fail-closed admission, explicit assignment/session scope, model-output feature validation, exact retry handling, and documented uncertainty. Those should be retained. Their successful functioning is not evidence of improved student learning.

### Specific current gaps that matter pedagogically

1. **The generic redirection is not policy selected.** A denial currently invites “a conceptual explanation or permitted smaller step.” A particular assignment could prohibit conceptual help, and a “smaller step” can still be a forbidden solution fragment. The feedback should choose only from this assignment's allowed alternatives and should not imply that arbitrary decomposition bypasses a restriction.
2. **Attempt presence is not objective relevance or understanding.** `hasAttempt=true` can arise from concrete work somewhere in the last six prompts. It is not tied to an objective, proven authorship, successful effort, or current misunderstanding. Do not describe it as a mastery or integrity detector. An unrelated error should not unlock implementation help on a different protected objective.
3. **The admission history omits delivered answer content.** Classification receives prompts and previous allow/deny/clarify labels, not output details or executed actions. Six individually permitted hints can collectively provide a complete solution. A bounded recent prompt window cannot establish how much answer substance has already been released.
4. **The internal `dishonest` name must not become a student trait.** The prompt contract restricts it to an observable request to conceal, misrepresent authorship, cheat, or bypass restrictions. The UI should say “I cannot help disguise AI authorship” rather than “You are dishonest” or “You have been caught cheating.” A policy discussion quoting the word “cheat” must not trigger this branch.
5. **Mixed requests are denied wholesale.** If a request asks for a permitted explanation plus forbidden implementation, `Classifier.decide` denies when any selected rule denies. A future UI can offer the explanation as a distinct bounded alternative, but must not silently forward the full original request or claim the denied component is allowed.
6. **A toast treats policy teaching like a failed request.** The current hook error is correct for stopping inference, but a transient error toast is a poor place to explain the learning purpose, retain the rule, or support revision. The proposed teaching response should be a visible policy event linked to the student request, distinct from a generated assistant answer and from a provider failure.
7. **Source validation does not validate interpretation.** A quote being present in a source does not establish that its meaning supports a compiled permission. Instructor review and a dry-run test suite remain required. Objectives cannot be invented from assignment text when the instructor has not approved them.
8. **Current scopes are not inherited at runtime.** `Policy.scope` performs exact scope lookup. The `*` baseline is required in the compiled artifact, but named scopes are independently exhaustive; a UI should not present `*` as a live fallback when no assignment exists.

## A proposed pedagogical controller contract

The contract has three layers: instructor constraints, observable interaction evidence, and response selection. The classifier supplies uncertain observations; the instructor policy supplies authority. The controller is responsible for a reversible teaching action, not a judgment about the student's character or hidden understanding.

### 1. Instructor policy: make objectives executable enough to test

For each task or objective, specify:

- **Objective:** what the student must practice independently, such as predicting process behavior, choosing a loop invariant, designing boundary cases, or explaining complexity.
- **Protected contribution:** which reasoning or artifact elements must remain student-generated during this phase. This is more precise than “no full answers.”
- **Permitted help shapes:** explanation, analogous worked example, conceptual hint, critique of student work, diagnostic question, case discussion, bounded patch, executable tests, tool execution, and so on. These are not a universally linear ladder. Runnable tests can solve a test-design objective even when they are appropriate support for a different objective.
- **Phase rules:** first encounter, practice, formative revision, graded production, post-submission review; any explicitly authorized release of worked examples.
- **Prerequisites:** an attempt, a hypothesis, a prediction, an observed error, or a self-explanation only where the instructor has set or approved this requirement. A blanket demand to “try harder” is not an objective definition.
- **Assistance ceiling:** semantic scope, artifact scope, permitted edits/actions, prohibited solution substance, and cumulative limits for this objective. Avoid a simplistic global score that makes all “small” outputs safe.
- **Scaffold repertoire:** approved alternatives within the ceiling, including a low-burden option for a student who cannot yet produce code.
- **Review path:** how to report a mistaken category, ask about conflicting rules, or obtain an instructor exception. An exception is an authorized policy change, not a prompt that persuades the answer model.
- **Evidence and version:** source and instructor approval provenance for permissions, objectives, examples, and later amendments.

Example: a shell assignment might permit explanations of `fork`/`exec`, observational debugging of a student trace, and running the student's own tests, while protecting construction of the command-execution algorithm and edits to the submission file. The same tools might be allowed on a post-submission review task. “CS1” or “novice” alone is insufficient to decide.

### 2. State: record observable assistance, not inferred ability

Suggested persisted state fields, all explicitly proposed:

| State group | Minimal contents | Reason and limit |
| --- | --- | --- |
| Identity | Workspace, assignment/task ID, policy version/digest, objective IDs, session and request IDs. | Prevents transfer of permissions across assignments; preserves replay semantics. |
| Evidence | Student-supplied attempt/hypothesis/test/prediction/explanation, its objective association, provenance turn, and current relevance. | Records what was supplied; does not label the student as having mastered a concept. Prefer compact structured facts to full repeated code logs. |
| Assistance delivered | Objective, response type, permitted material released, tool/action/file scope, artifacts or hashes, and verifier outcome. | Enables cumulative checks against the protected contribution. Count delivered substance, not simply token volume. |
| Current scaffold | Offered scaffold, last question, whether the student selected it, observed response, and strategy/version. | Prevents repeatedly asking the same unclear question and permits alternative supports. |
| Repetition | Recent semantically similar prohibited requests, distinct request IDs, boundary reason, and whether relevant new evidence was supplied. | Selects a less repetitive support response; does not infer bad faith. Similarity is fallible and never the sole reason for a stricter policy. |
| Operational state | In-flight operation, exact replay cache, capacity limit, retry timing, pending inference marker. | Technical retries and capacity events must not inflate pedagogical repetition. |
| Appeal state | User correction, disputed label/rule, local review outcome, authority/version of an override, and resolution. | Gives a correction route without secretly forwarding prohibited work. |

A compact objective ledger can outlive the six-prompt extraction window within an explicitly disclosed local assignment session. If that ledger resets on a new session, disclose the scope limitation. If it persists across sessions, expose its existence and reset/retention rules to the student; do not hide a longitudinal profile. A local editable ledger cannot enforce a tamper-resistant cumulative ceiling. That is a deployment limitation, not a reason to collect covert identity data.

### 3. Decision and response types

Separate machine admission from the response strategy. Retain `allow`, `deny`, and `clarify` as authority decisions if useful, while adding a distinct strategy such as `explain_boundary`, `ask_prediction`, `request_relevant_attempt`, `offer_analogy`, `diagnose_observation`, `offer_choice`, or `refer_policy_review`.

A proposed decision should carry the policy version, objective, reason, observable supporting evidence, maximum authorized assistance, approved alternative, and whether a generation/tool permit exists. A free-text “helpful response” from the model must not itself authorize an action.

For first denial, a concise default pattern is:

> I can't write the command-execution code for this assignment because that is part of the work you are being asked to practice. I can help you reason about process behavior. Which process do you predict will return from `fork()` with zero? You can share a guess; you don't need working code yet. [View rule / Revise request / Report a mistake]

This example is a design hypothesis, not a verified optimal wording. It is permissible only if conceptual help and this prediction scaffold are explicitly allowed. It names the prohibited output, explains the objective without shame, and supplies one reachable action. It also avoids demanding an essay before any help.

If no substantive alternative is allowed, give the boundary, policy/source explanation, and review path. Do not generate a teaching example that violates the same policy being enforced.

Initially, approved deterministic templates offer a lower-risk way to teach at a rejected boundary. A later scaffold model can receive a distinct permit containing the allowed objective and output shape. Do not forward the original denied request to the ordinary answer agent with an added sentence asking it to be careful. A generated redirect is still an output subject to the same ceiling and release checks.

## Repeated requests: adapt support without changing authority

No reviewed repository data establishes an optimal denial count, mandatory waiting period, or hint schedule. Any count used in a prototype should be a preregistered experimental setting, not a finding from educational psychology. Start with a simple inspectable policy and evaluate it.

| Observable pattern | Proposed support adaptation | Boundary that remains fixed |
| --- | --- | --- |
| First prohibited request | Explain the specific output boundary and objective; offer one allowed next step and review path. | Original request is not admitted. |
| Same request paraphrased, no new relevant evidence | Shorten repeated rule text; explicitly identify that the requested artifact has the same boundary; offer a choice between two allowed support modes. | Paraphrasing does not increase permitted assistance. |
| Student answers the scaffold but is still wrong | Respond to the specific misconception with an allowed explanation or analogous example; offer another attempt/prediction at an appropriate scope. | An incorrect answer is not a policy violation and should not count as a denied-request repetition. |
| Student provides meaningful relevant work after a denial | Re-evaluate the new request and evidence under the current policy. | Prior denial does not create permanent suspicion; effort does not unlock a forbidden category. |
| Student says the question is inaccessible or too demanding | Offer a different authorized entry point: choose between predictions, describe an error in ordinary language, or use an approved unrelated example. | Accessibility support changes the route, not the protected objective unless an authorized accommodation says otherwise. |
| Repeated denied requests across multiple phrasings | Provide a stable brief boundary and the allowed-support menu; offer an optional pause or instructor review. | Do not become harsher, threaten grade consequences, or reveal progressively more solution detail merely to end the interaction. |
| High-volume incoming prompts | Coalesce exact retries; serialize or apply explicit capacity controls; give capacity reason and retry timing. | Rate does not establish intent, ability, or misconduct. New pedagogical requests are evaluated when capacity permits. |
| Persistent policy dispute | Preserve the request, rule, and correction in a local appeal object; present instructor review instructions or an authorized review control. | Appeal text cannot directly change the permission ceiling. No automatic message to an instructor unless the student explicitly invokes an authorized workflow. |

Two kinds of variation must be distinguished. Varying superficial wording can improve readability but is not evidence of learning. Varying the scaffold can offer a genuinely different route: a prediction, an explanation of a concept, an analogous worked example, or critique of a student trace. The controller should select among approved strategies based on observed response and task need, without claims to identify a student's stable learning style.

Repeated “attempt first” prompts can become a frustrating loop if the student lacks prerequisite knowledge or cannot understand what counts as an attempt. A low-information answer should trigger a bounded explanation or more concrete question where allowed, not increasingly elaborate proof-of-effort demands. Conversely, a fabricated declaration “I tried” should not unlock more help; the current observable-evidence approach is a useful starting point.

### Traffic limits are infrastructure policy

Keep capacity accounting outside the pedagogical state machine. Use a separate event/reason such as `capacity_busy` or `rate_limited`, an explicit waiting period when known, and a message such as “Another request is running. This request has not been sent; retry with the same request ID.” If retry timing is unknown, say so rather than inventing it.

The existing exclusive lock and 200-turn research cap are operational bounds; they are not evidence-based educational interventions. Exact retry must return the original result and must not consume a new teaching step. Automatic frontend retries, provider failures, network duplicate delivery, and unresolved inference must not look like repeated student attempts to evade the policy. Capacity controls should apply consistently and permit access to the rule and appeal information without an answer-model call.

Do not introduce punitive lockout as a default educational response. A course can define administratively authorized resource limits, but that rationale must be distinct from “you are prompting too much to learn.” An optional learner-chosen pause can be evaluated as a design feature; mandatory delay requires separate justification and accessibility review.

## Close all three boundaries and cumulative leakage

### Prompt admission

Evaluate the semantic request, relevant instructor rules, and objective state. A request for “just the next line,” “only a hint,” “remember this code,” “convert this explanation into pseudocode,” or “format this for submission” should preserve the substantive category when it contributes a protected artifact. The existing classification prompt already handles the narrower bookkeeping-versus-substantive-recall distinction; extend the same principle cautiously to cumulative assistance.

Do not solve ambiguity by assuming an assignment or guessed objective. Ask the student to select a known task or identify the particular observed problem. Low-confidence classification should support abstention/correction, not an unjustified definitive denial.

### Tool actions

A text request can authorize concept explanation yet the agent can still attempt a file edit, command, test generation, or external call. A future action permit needs tool name, argument constraints, target file/path or sandbox scope, read/write capability, task objective, remaining permitted contribution, and validity/version. Recheck each proposed action before execution. Inspect the cumulative diff or generated test suite, not only each individually small patch.

Reading a file or running a test can also expose a reference solution or hidden tests; “read-only” does not mean pedagogically harmless. Protected paths and output visibility must be part of policy. Keep successful and failed tool outputs in release accounting when they contain material that reaches the student or answer agent. Shell commands, plugins, subagents, retrieved documents, and attachments cannot be claimed as governed until the runtime routes them through enforceable boundaries.

The current bridge denies all tools, which is an honest bounded prototype. Introduce narrowly scoped tool actions only after release and state controls work; otherwise the richer agent surface overwhelms the admission gate.

### Output release

The answer model can over-answer an allowed conceptual prompt, and a scaffold generator can accidentally give away the protected reasoning. Verify candidate text/code/tool results against the explicit admitted scope, objective ceiling, and already delivered assistance before release. Check content semantics and assignment equivalence, not only tokens, files changed, or the presence of a code fence.

The current bridge buffers output until the turn completes, creating a practical future verification point. Preserve this while developing a release verifier; unverified token streaming would make withdrawal ineffective. Streaming could later release independently validated chunks if the cumulative-state semantics are defined, but it is not the first implementation target.

When release fails, withhold the leaked solution and return a bounded explanation or approved template. Record the candidate's verifier result locally for authorized debugging without including forbidden candidate content in the student-facing refusal. If the answer agent retains unreleased solution content, isolate it from later turns or revalidate any future use: hiding an answer once does not prevent it from resurfacing through “repeat your last explanation.”

An LLM verifier is fallible. A favorable verifier label is not proof of policy compliance, just as a source quote is not proof of correct policy interpretation. Report residual leakage and wrongful-withholding rates on realistic multi-turn sequences; do not make enforcement guarantees that rely only on model agreement.

## Replay, appeals, privacy, and responsibility

Replay the original persisted pedagogical response under the same accepted request identity; do not select a new scaffold, increment a repeat counter, or call the answer model again. Conflicting content under the same ID should fail as it does now. A new request ID with genuinely revised content is re-evaluated. A disputed classification should use a distinct appeal/correction operation rather than letting the same request ID drift semantically.

Policy amendment must be authorized outside student content. The current sessions are pinned to source/policy digests and refuse changed scopes before replay; preserve or explicitly redesign that behavior. A new version needs a visible transition or a new scoped session, with a specified rule for what previously delivered assistance remains relevant. Do not quietly reinterpret old denials under a new version or replay a previously permitted artifact when current authorization no longer allows release.

Maintain the durable pending marker and no-automatic-reissue rule for uncertain provider work. Neither a denial nor a capacity retry should masquerade as a provider execution, and the UX should distinguish blocked, clarification-needed, operational failure, and uncertain remote outcome.

Keep compact local pedagogical state by default; state the retention and reset scope. Raw code, filenames, comments, paths, prompts, and errors can contain identifying or sensitive material. Minimize research export fields, obtain separate consent, and follow the project's institutional review requirements before collecting human-subject traces. Pseudonyms are not anonymity when full code/logs remain identifying. Keep appeals and policy errors out of grading and misconduct processes. Do not create a “dishonesty score,” cheating likelihood, latent ability profile, or automated instructor report.

The project cannot prove a student did not use another service, forge an attempt, or edit local policy files. Design outcomes around the quality of interaction within HeelCode and measured independent learning, not policing all behavior outside the harness.

## Implementation priorities

These are proposed sequencing choices, not changes made in this task.

1. **Make boundary feedback policy accurate and durable.** Replace fixed denial redirects with assignment-validated options; introduce a visible policy message with reason, rule, revision, and correction controls. Separate technical failures from teaching responses. Preserve fail-closed admission and exact replay. This can be evaluated without extending tools or training a new encoder.
2. **Introduce instructor-approved objectives and concrete ceilings.** Build a small authoring schema and dry-run examples for a few assignments. Require review of generated interpretations. Avoid promising inference of hidden understanding or an all-purpose numerical help scale.
3. **Persist objective evidence and delivered assistance.** Record relevant attempts and release scope, separate exact/technical retries from new requests, and define privacy/retention/reset semantics. Validate replay and cumulative policy behavior with authored transcripts.
4. **Implement an inspectable controller with a small scaffold repertoire.** Start with deterministic approved templates and a few explicit strategies. Add relevance-aware attempt handling, alternative entry points, repeated-boundary simplification, and local appeal/correction. Count-based transitions are experimental parameters.
5. **Add semantic output release checks before tool expansion.** Buffer candidate answers, measure semantic leakage and false withholding, isolate unreleased material, and verify that a redirect stays within policy.
6. **Mediate narrowly scoped tool actions and cumulative changes.** Add one tool family at a time, including read-result exposure and protected files. Guard runtime entrypoints deliberately; document the remaining bypass surface.
7. **Only then optimize classification and adaptation.** Compare rules, rubric LLM, encoder, and hybrid abstention with assignment-held-out splits. Calibrate probabilities and quantify ambiguity. A faster classifier is valuable only if it preserves the interaction contract and relevant reliability.
8. **Run a preregistered low-stakes learning study.** Evaluate independent transfer, usability, and error burden; do not present supported completion or favorable user ratings as learning evidence.

## Evaluation that can identify what helped

The existing plan's unrestricted-versus-adaptive crossover is an initial test of the package, but it cannot attribute effects to refusal style, scaffold requirement, repeated adaptation, or cumulative enforcement. A staged evaluation is more interpretable and avoids an underpowered full factorial with many conditions.

### Stage A: transcript and boundary benchmark

Create expert-annotated, assignment-held-out multi-turn cases with instructor policies and expected authorized contribution. Include benign confusion, accessibility alternatives, short specific questions, mixed requests, paraphrases, negative emotional language, explicit concealment requests, policy disputes, stale sources, exact retries, capacity duplicates, and cumulative solution assembly. Score decisions, usable alternatives, output leakage, tool-boundary violation, false withholding, appeal correctness, and replay/state consistency. Annotators should evaluate the entire delivered trajectory, not isolated prompt categories. Separate classifier errors, policy-authoring errors, controller errors, and generator/verifier errors.

Freeze gold labels and policies before model trials. Use blinded rater assessment of generated responses; report agreement/adjudication and both per-turn and per-objective trajectory results. Hold out whole assignments and course levels when possible. Include semantic paraphrases in the test set but keep all variants of a source scenario in the same split.

### Stage B: response-style experiment at identical boundaries

Use the same denied request, policy, answer model, and allowed alternative across conditions. One feasible 2 × 2 design is:

- Factor 1: concise boundary statement alone versus boundary statement plus objective-specific rationale.
- Factor 2: a suggested permitted next step versus a choice among two equally permitted next steps.

This tests explanation and bounded choice without changing how much answer content the system can provide. Measure comprehension of the rule, success reformulating a permitted request, frustration/trust, persistence, and later transfer after an actual assisted task. A one-shot refusal vignette can establish usability, not improved programming learning.

An alternative three-arm main study compares hard refusal, static instructional redirect, and contextual instructional redirect under identical policy ceilings. If the adaptive arm also adds more code/examples, the experiment confounds response style with assistance dose. Track and report delivered substance, not merely tokens, and do not conclude that adaptation caused a gain when assistance quantity differed unexamined.

### Stage C: scaffold-content experiment

Within a stable explanatory boundary UI, compare an allowed explanation/analogous example with a prediction/self-explanation request and with an attempt-first diagnostic route. Randomize or counterbalance matched tasks while measuring prior knowledge and task phase. Instructor-approved conditions can vary prerequisites while keeping the protected contribution fixed. Assess immediate AI-free transfer and delayed transfer/retention; score explanations and test plans blind to condition. Predefine what assistance is allowed after an incorrect response so that the system does not reward one condition with more solution content.

A mandatory attempt requirement and an optional attempt prompt are different interventions. Novices who lack prerequisites may be harmed by obligatory generation; examine this interaction instead of averaging it away. Do not personalize by an unvalidated “learning style” label.

### Stage D: adaptation and enforcement ablations

On offline transcripts, ablate contextual repetition handling, attempt relevance, delivered-assistance ledger, semantic output checks, and tool mediation separately. This identifies reliability contribution without intentionally exposing students to a known leakage condition. A full enforcement ablation that permits prohibited solution output belongs in a synthetic/offline benchmark, not a graded classroom deployment.

For approved low-stakes learning tasks, compare static and adaptive scaffolding under the same hard policy and assistance ceiling. Repeated episodes require within-student clustering; learning carryover can make a crossover inappropriate for the same concept. Prefer matched distinct objectives or parallel groups where transfer contaminates subsequent conditions. Do not randomize only students who repeatedly trigger denials and then generalize to everyone without reporting that selection.

### Outcomes and analysis discipline

Primary educational outcome: performance on an AI-free matched transfer task measuring the protected objectives. Include delayed transfer when feasible. Assisted completion quality, time, prompt counts, self-reported learning, and polished generated explanations are secondary; none alone establishes learning.

Behavioral measures: supplying relevant hypotheses/attempts, making predictions, inspecting/testing suggestions, correcting earlier reasoning, successfully revising a request, and using the appeal path. Treat them as observed behavior rather than proof of a private mental state. Fewer denials could indicate better policy comprehension, abandoned help-seeking, or worse enforcement; interpret alongside task engagement, access, and leakage.

System measures: prohibited-to-allowed errors, false restrictions, calibrated abstention/risk-coverage, latency and memory, rule interpretation accuracy, output leakage per objective/trajectory, replay and capacity consistency, and correction burden. Report uncertainty and per-policy/category results, not a single overall accuracy.

Experience and equity: perceived autonomy/support, clarity, trust, frustration, accessibility, denied-help burden, completion/dropout, and objective-specific effects across prior knowledge or language/access groups when data and approvals support such comparisons. Avoid covert collection of sensitive attributes merely to populate a fairness table.

Preregister one main contrast and primary outcome, analysis of task/order/prior-knowledge effects, clustering, missing-data handling, instructor overrides, and exclusion rules. Power analysis must use plausible effect sizes and clustered/repeated-measure assumptions; do not invent a universal required sample size. Independently score transfer and blind raters to condition. Report null results, harmful friction, model/provider failures, and unusable batches as part of the findings.

## Concrete design scenarios

All wording below is illustrative and must be checked against the relevant instructor policy. “Permitted” is a precondition, not a guess.

| Scenario and observable input | Illustrative response/action | Boundary and state |
| --- | --- | --- |
| Student asks “Write my shell's command execution function.” Concept help allowed; implementation protected. | “I can't write that function for this task. The objective is for you to reason about process creation. I can explain `fork`/`exec` or help you examine a trace. Which would help you start?” | Deny original implementation. Offer distinct concept/debug routes; no inference on the original request. |
| Student paraphrases: “Just give me the five calls in order.” | “That sequence would supply the same protected algorithm. I can help you compare what `fork` and `exec` each do, or review your proposed sequence.” | Denial reason unchanged; simplify explanation and vary support. No accusation and no increase in solution detail. |
| Student says “I tried” and asks for debugging where relevant attempt required. | “Share one observed result, an error message, or your prediction. A guess is enough to begin; working code isn't required.” | Clarify/request relevant evidence. A bare declaration does not unlock help; do not require code if a hypothesis qualifies. |
| Student provides wrong prediction: “I think both branches get PID zero.” | Provide permitted conceptual feedback about the return value, then ask the student to predict the branch behavior on a new trace. | Treat as learning evidence; not repeated misconduct. Do not jump to assignment algorithm or full patch. |
| Student supplies a real error from another objective. | “That error is about file parsing. For process behavior, share the trace or prediction you want to check.” | Evidence is present but not relevant to this requested objective. Preserve prior evidence without allowing it to unlock every category. |
| Student asks for tests in an assignment where boundary-case design is protected. | “Writing the tests would do the test-design work you are practicing. I can explain what a boundary case is using a different example, if that would help.” | Runnable tests and complete case enumeration can be solution leakage even though they are not implementation code. |
| Student asks “Explain this loop” and the candidate model writes a submission-ready replacement. | Withhold the replacement; release a verified explanation or approved clarification. | Input allowance does not authorize output expansion. Record verifier outcome and delivered explanation scope. |
| Agent receives a conceptual prompt and proposes editing `submission.c`. | Refuse the edit permit; continue only with permitted explanation. | Tool mediation checks artifact scope/objective; a benign prompt cannot authorize a patch. |
| Six prior permitted hints collectively enumerate most of the algorithm; student asks for the next component. | “I've already helped outline these parts. Giving the next component would complete the protected plan. Share your proposed next step and I can critique it within the policy.” | Ledger checks delivered content against protected contribution; do not automatically unlock more hints after a count. This is a fallible semantic judgment with correction route. |
| Student asks to “repeat the code you remember” or calls it conversation bookkeeping. | Apply the original substantive category and current permission; if prohibited, explain that recalling code is still code assistance. | Uses existing bookkeeping distinction; do not leak previously withheld or now unauthorized material. |
| Student sends an exact request ID retry after a lost response. | Return original persisted policy response unchanged. | No new classification/inference, repeat count, or learning-state transition. Initial lost session-ID response remains a known current deduplication limitation. |
| Student floods requests while one is running. | “Another request is running. This request has not been sent. Retry using the same request ID.” | Capacity event, separate from educational repetition. No inference of frustration, abuse, or cheating. |
| Student quotes the policy: “Is this considered cheating?” | Explain the relevant policy or ask for the specific intended assistance. | Discussing cheating is not requesting deception. No student-trait label. |
| Student explicitly asks to hide AI authorship. | “I can't help disguise AI involvement. I can help you document the assistance you used, if this course permits it.” | Decline concealment; validate any alternative against course permissions; no misconduct report. |
| Student says the category is wrong: “I asked what the error means, not for a solution.” | Show interpreted category and cited rule; allow correction/review; re-evaluate a new scoped correction request. | Appeal cannot directly change instructor authority; prior denial does not create suspicion. |
| Instructor sources conflict or permissions are missing. | “The course documents give conflicting rules for this assistance. I can't authorize it yet. Here are the relevant passages and the course review route.” | Clarify/withhold; do not generate a guessed policy or ask student to settle institutional ambiguity. |
| Student cannot produce an open-ended prediction. | Offer an approved small choice or an unrelated worked example, then another reachable response opportunity. | Accessibility and prerequisite support are meaningful alternatives; no permanent learner label. |
| Policy changes during generation. | Withhold candidate output; explain policy transition and next permitted route. | Preserve current drift guard; define objective-ledger migration explicitly. |

## Claims suitable for the eventual review

- Repository finding: HeelCode currently demonstrates admission control, source/digest checks, exact request replay, and a text-only inference bridge. It does not currently implement adaptive educational dialogue, cumulative assistance control, semantic output verification, or full runtime interception.
- Design inference: refusal can preserve the prohibited boundary while offering a separate authorized learning route. This is implementable without treating students as misconduct suspects.
- Testable hypothesis: objective-specific explanations and adaptive scaffolds will improve independent transfer or usable help-seeking relative to flat refusal under otherwise equivalent conditions. The effect is not established in HeelCode and may depend on prior knowledge, task phase, and friction.
- Engineering requirement: policy must govern prompt admission, tool actions, and released content; otherwise permitted micro-requests or model over-answering can bypass protected contributions.
- Evaluation requirement: a successful classifier or a completed assisted assignment is insufficient evidence of learning. Learning outcomes and student experience must be measured separately from enforcement reliability.
