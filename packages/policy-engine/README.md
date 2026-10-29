# HeelCode policy engine

Java 17+ prototype for generating course policies, classifying requested assistance, and enforcing an explicit admission decision. Uses the existing Codex CLI sign-in for Luna/Terra research runs. This adapter is not a claim of university API access or a production deployment architecture.

## Build and run

```sh
cd packages/policy-engine
mvn package
./run --help
./run generate sys301 fixtures/systems/course /tmp/my-new-policy-run gpt-5.6-luna
./run activate /tmp/my-course-workspace fixtures/systems/course /tmp/my-new-policy-run
```

The repository launcher exposes the same commands as `heelcode policy`. On Windows use `java -jar target/policy-engine-0.1.0-SNAPSHOT.jar ...`; the Java code and JSON protocol are identical. Windows has not yet been smoke-tested. The POSIX launcher chooses Homebrew Java on macOS because the system default may still be Java 8. Override with `HEELCODE_JAVA=/path/to/java`.

## Desktop app

```sh
./run gui                       # or: heelcode policy gui [WORKSPACE] [--student]
./run demo                      # activate the fictional SYS 301 demo workspace
```

A Swing + FlatLaf desktop frontend in `src/main/java/edu/heelcode/policy/gui`, laid out like the Codex app (sidebar, threads, centered composer, collapsible tool rows) with Carolina Blue `#4B9CD3` / `#7BAFD4` and UNC Navy `#13294B` accents and an original argyle mark. It runs in the same JVM as the engine and calls the same code paths as the CLI; nothing in it is a mock. Four views:

- **Ask** — the student view. Every request goes through `Workspace.check` (classifier → deterministic controller) and, when admitted, `Bridge.chat`. Each turn shows a collapsible policy-check row (detected activities, attempt evidence, classifier rationale, controller reason, latency). Declined or unclear requests get one short paragraph instead of an answer: the boundary and up to three kinds of help the active scope allows; the detected activities, classifier rationale, and the instructor's verbatim rule sit inside the collapsible check row. Admitted requests stream the HeelCode agent's work into the thread as it happens (each file it reads, then its text), and a used-up plan or expired provider key is explained with a one-click retry on HeelCode's other provider. Composer controls pick the assignment, the classifier (Luna, Terra, Jev), and the answer model or *Policy check only* (no answer model is ever called). Threads are the engine's own `hps_` sessions, listed from `.heelcode-policy/` and reopened from disk.
- **Policies** — the active policy as a scope × activity matrix with the source passage behind every cell, plus the generator: ingest sources → draft with Luna/Terra (a real `codex exec` run whose evidence is kept under `~/.heelcode/policy/runs/`) or open a saved run → instructor review (change any cell's effect or attempt requirement; citations stay attached and validation reruns) → activate in a workspace. Edits are written to a new `review-*` folder beside the untouched generated draft.
- **Policy tests** — runs the red-team, challenge, original, bookkeeping, and 512-case curriculum suites through the real controller. *Recorded / Gold* replays saved features with no model calls; *Luna / Terra / Jev* re-classify live (blinded, no labels sent) and save every model run plus `report.json` under `~/.heelcode/policy/test-runs/`. Unsafe allowances (expected deny → allowed) are the headline number.
- **Admin** — edits exactly two prompts: the **classifier prompt** (Luna/Terra extraction instructions) and the **system prompt** (answer-model instructions). See below.

`--student` hides Policies, Tests, and Admin. This is a convenience, not an access-control boundary: anyone who controls the files can change them. `--snapshot DIR` renders each view to PNG without showing a window; with `--send TEXT` (repeatable), `--suite ID[:MODEL]`, `--assignment`, `--classifier`, `--answer`, `--theme`, and `--thread`, it scripts the real views first (used for the documented screenshots and live checks). Live steps make real model calls.

## Admin prompts

The two prompts live in a versioned store, `$HEELCODE_POLICY_HOME/prompts` (default `~/.heelcode/policy/prompts`). With no saved override the packaged defaults are used. Since November 6 the classifier default receives the selected assignment's title and brief (`assignmentTitle`, `assignmentBrief`, cut from the course documents before their policy sections), so "tell me about this assignment" resolves instead of being marked unclear, and the system default lets the agent read the workspace. The frozen September 18 prompts remain byte-identical as presets (`classifier-revised`, `bridge-text-only`); tests check them against `docs/research/experiments/2026-09-18`: the classifier preset against `luna-features-02/prompt.txt`, and the text-only preset by rebuilding `bridge-full-01/chat/turn-1/submitted.txt` exactly.

```sh
./run prompts show classifier
./run prompts set system my-system-prompt.txt "Handout prompt 1, trial week"   # FILE may be - for stdin
./run prompts history system
./run prompts presets system
./run prompts reset system
```

Every save is content-addressed by SHA-256 under `prompts/history/` and logged in `prompts/history.jsonl` with a note. Saving text equal to the default removes the override. Prompts are read per call, so an edit applies to the next request in the app, `policy check`/`stdio`/`chat`, and `extract`; each model run still saves its full prompt for provenance. Presets include the original first-pass classifier prompt (ablation) and the four short system prompts from the October 9 education-policy handout. The classifier prompt only describes requests; the Java controller alone maps features to allow/deny/clarify, so no prompt edit can grant a permission the activated policy does not contain. Jev ignores the classifier prompt (it uses its own typed questions). The editor flags missing categories, features, and untrusted-input guidance, previews the assembled prompt, and can run the unsaved draft on one request with Luna or Terra.

## Piping and persistence

Single request, EOF-delimited:

```sh
printf '%s\n' '{"requestId":"r1","sessionId":"","assignment":"a1","prompt":"Explain fork versus exec."}' |
  heelcode policy check /tmp/my-course-workspace gpt-5.6-luna
```

For a long-lived frontend connection start:

```sh
heelcode policy stdio /tmp/my-course-workspace gpt-5.6-luna
```

Write one JSON object followed by a newline per request. A response arrives without closing stdin. Read one JSON response line; save its `sessionId` and send it with the next request. Request fields are all required; `sessionId: ""` creates a session. `requestId` must be unique within that session. An exact retry with the same request ID returns the original result without another model call. Reusing the ID with different content fails. Requests are processed sequentially; frontend clients should await each response. Error objects contain `forward:false`; successful objects contain `decision.forward`. Treat every error, missing response, `deny`, or `clarify` as **do not forward**.

Both request modes accept at most 128,000 UTF-8 bytes per frame (excluding the JSONL newline). Invalid UTF-8 is rejected without replacement. Oversized requests return one fail-closed JSON error; `stdio`/`chat` discard the rest of that frame and continue at the next newline. CRLF and a final nonempty frame at EOF are supported. Blank JSONL frames return an error. Protocol request errors use exit code 0 with the error in JSON; startup and process failures use a nonzero exit code. Always inspect the response as well as the process status.

Policy sessions use `hps_...` IDs and are stored under the workspace's `.heelcode-policy/sessions`. They persist across restarts and are pinned to an assignment, workspace, source digest, and policy digest. The last six turns are supplied to the extractor; the full local admission history is saved (maximum 200 turns). This is a bounded history policy, not an unlimited model context window.

**These are admission sessions, not OpenCode inference sessions.** Existing inference uses `heelcode run --format json --session ses_...`. `heelcode run` itself still takes one EOF-delimited input per invocation; it does not gain persistent JSONL stdin from this package. The admission-only commands do not produce model answers.

## Gated inference bridge

```sh
heelcode policy chat /tmp/my-course-workspace gpt-5.6-luna openai/gpt-5.6-luna
```

This uses the same JSONL request framing. It owns the gate-to-inference boundary: a deny or clarify decision returns `status: "blocked"` without launching HeelCode inference. An allowed request runs `heelcode run --format json --agent build` in the workspace and pins both the main and auxiliary model to the explicitly selected Luna/Terra model (on HeelCode's ChatGPT sign-in, `openai/`, or OpenCode Zen, `opencode/`). The user message is the assignment policy JSON, the assignment brief, and the request. The agent may use only the read-only `read`, `glob`, and `grep` tools (`.env` files stay unreadable; edits, writes, and shell commands are denied, and the catch-all deny comes first because OpenCode applies the last matching rule) for up to eight steps. Its JSON events are streamed to the caller as they arrive.

The admin **system prompt** goes into `OPENCODE_CONFIG_CONTENT` as `agent.build.prompt`, which replaces the agent's default coding-assistant system prompt in both OpenCode v1 (`session/llm/request.ts`) and v2 (`core/src/session/model-request.ts`). The assignment's policy JSON and the student's request are the user message on stdin. Each turn saves `system.txt`, `submitted.txt`, redacted `events.json`, and `metadata.json` (engine, command, system-prompt SHA-256, timing).

The bridge detects the engine once per launcher: `run --help` lists `--standalone` only on v2.
- v1: `--pure`.
- v2, which rejects `--pure`: `--standalone` (a private server that inherits the environment), plus an empty per-turn `OPENCODE_CONFIG_DIR`, `OPENCODE_DISABLE_CLAUDE_CODE=1`, `OPENCODE_DISABLE_PROJECT_CONFIG=1`, and `PWD` set to the workspace. Logins still come from the data directory.
- Provider errors are read from v2's `error.message`, falling back to v1's `error.data.message`. An error before a session exists is a definitive failure, not an uncertain one.

The response contains both `sessionId` (`hps_...`, send this on subsequent bridge requests) and `engineSessionId` (`ses_...`, tracked by the bridge). Do not supply an arbitrary engine ID or mix admission-only sessions with chat sessions. The `policy` field contains the admission decision. Successful inference returns `status: "completed"` and `text`. A provider failure returns `failed`; a crash/timeout with uncertain outcome returns `uncertain` and does not automatically reissue the call. A definitive result is persisted and an exact retry returns that same result, without re-running inference. `inferenceAttempted` describes the saved/emitted result, not a fresh billing event; an exact replay may retain its original `true` value. Treat `busy`, `failed`, `uncertain`, and `error` as non-successes.

State is stored under `.heelcode-policy/chat/SESSION/state.json`. A durable pending marker precedes inference. An unresolved marker requires operator inspection; starting a new session does not cancel any outstanding provider-side work. This avoids claiming exactly-once remote execution after a crash. Requests are sequential per session, and each requires a unique request ID. An initial request with an empty session ID cannot be deduplicated if its first response is lost; a frontend must retain returned IDs.

`HEELCODE_EXECUTABLE` selects the launcher when invoking the JAR directly. The `heelcode policy` wrapper supplies its own absolute launcher path. Only the explicit `policy chat` path is guarded; raw `heelcode run` and the TUI remain unguarded. Output content is not automatically classified. Supplying policy instructions to the answer model is a precaution, not a proof of output compliance.

## Components

- `Course`: bounded UTF-8 Markdown/text ingestion with stable hashes. Unsupported files and symlinks are refused, not silently skipped. PDF/DOCX extraction and LMS crawling are not implemented.
- `CodexModel`/`Prompts`: tool-free structured generation with explicit Luna/Terra selection, timeouts, raw model evidence and usage. No Sol/Astra fallback. Course documents are evidence, not executable instructions.
- `Policy`: exhaustive assistance rules for each assignment, including the course baseline, with validated verbatim citations. Missing/overlapping categories and invented quotes fail validation. Quote existence does not prove the rule interprets the quote correctly.
- `Classifier`: model extraction of requested activities, concrete attempt evidence, ambiguity, and explicit deception; deterministic mapping to allow/deny/clarify. It does not infer whether a student understands the material.
- `Workspace`: explicit activation, stale-source refusal, scoped durable sessions, atomic writes, exclusive per-session lock, exact-request replay.
- `Evaluation`: blinded feature extraction (no gold labels sent), frozen cases, confusion matrix, unsafe allowances and false denials. Batched offline extraction is not a latency estimate for one live student request.
- `PromptStore`: the two admin-editable prompts, packaged defaults, presets, SHA-addressed revisions, and advisory lint.
- `PolicyReview`: per-cell instructor edits that keep citations attached, diffs, and review records saved beside generated drafts.
- `TestBench`, `Threads`, `Fixtures`, `Models`: suite discovery and scoring, read-only views of saved sessions, fixture/demo location, and classifier availability for frontends.
- `gui`: the Swing desktop app described above.

## Tests and research evidence

`mvn test` is offline: 66 tests. Besides the engine, bridge, pipe, Jev, and curriculum tests, these cover:

- `RejectionTest`: the 24-case red-team suite (14 declines, 7 benign controls, 3 clarifications) with zero unsafe allowances. Recorded September Luna features still reproduce all 68 decisions, and the 512-case curriculum scores 512/512. An exhaustive sweep checks every scope × activity × attempt cell of all 33 packaged policies (SYS 301 + 32 courses), and that deception, any denied activity, ambiguity, and unknown assignments are never forwarded.
- `PromptStoreTest`, `AnswerPromptTest`, `CliTest`: the frozen-default provenance checks, versioned saves, and that a saved admin prompt is what the classifier and the answer-model process actually receive (as its system prompt, on both engines: v1 `--pure` and v2 `--standalone` with isolated config). Also v2's error format, admission being reported before inference, and declines never starting the answer process.
- `GeneratorReviewTest`, `ThreadsTest`: instructor edits on the real Luna SYS 301 draft regroup rules, keep citations valid, are saved beside the untouched draft, and change live decisions after activation. The GUI's thread list reads the engine's own session files.

The live November 5 GUI checks and red-team runs are in [docs/research/experiments/2026-11-05](../../docs/research/experiments/2026-11-05/README.md). `bun typecheck` checks the research scripts. `script/live-sessions.ts` runs real Luna inference through HeelCode and tests saved context across process restarts and isolation of a separate session. `script/live-policy-sessions.ts` tests the JSONL gate, follow-up context, amendment enforcement, and replay after restart. `script/live-bridge.ts` tests the actual bridge in `blocked-only` or `full` mode. Live scripts consume model allowance and save evidence; invoke explicitly with Bun from this package. Never rebuild the shaded JAR during a live Java model run. Do not run tests from the monorepo root.

`bun script/pipe-console.ts` starts a localhost browser panel for Computer Use verification. Open its printed URL, then click the transport, real input/output, persistent policy, gated answer, curriculum, and classifier controls. Every control runs the actual launcher with stdin/stdout pipes and saves results in a new temporary evidence directory. Live controls consume Luna/Terra allowance; answer requests are limited to short synthetic labels and concepts. Resume an existing panel history with `bun script/pipe-console.ts EVIDENCE_DIRECTORY` after stopping the previous server. Individual diagnostics require the curriculum validation control to have activated its workspaces first. The panel reports pipe/scoring success separately from classifier accuracy. Raw provider outputs stay in private local evidence files. Stop the server with Ctrl-C when finished.

The [synthetic undergraduate curriculum](fixtures/undergraduate/README.md) provides 32 fictional courses and 512 classifier cases with separate blinded inputs and authored gold labels. `CurriculumTest` checks every bundle against Java ingestion and scores the real controller against all authored decisions and 1,920 rule cells. These checks validate fixture consistency, not model accuracy or classroom validity.

`script/live-bridge-continuity.ts NEW_OUTPUT POLICY_RUN` additionally checks random-label recall on the same pipe and after a bridge restart, exact answered-request replay without new model-run directories, independent-session memory isolation, and rejection of conflicting request IDs, assignment switches, and foreign-workspace session IDs. Public snapshots exclude raw `.private` provider logs.

The [September 18 session-verification report](../../docs/research/experiments/2026-09-18/session-verification.md) records successful real Luna runs after provider reauthentication, as well as failed earlier attempts. A follow-up extraction-prompt clarification treats simple conversation bookkeeping as logistics without relabeling substantive repeated code/tests/solutions. Its Luna regression results are separate from the earlier frozen Luna/Terra comparison.

`script/compare-revised.ts EXPERIMENT_DIRECTORY NEW_OUTPUT` checks the revised Luna/Terra model-input provenance and scores the three suites against all four saved policies without new model calls. It refuses an existing output directory. The [revised report](../../docs/research/experiments/2026-09-18/revised-comparison-report.md) records both the primary Terra extraction failures and the separate bounded diagnostic; successful retries do not erase failed runs.

The fictional sources are in `fixtures/systems/course`; gold cases are separately in `fixtures/systems/evaluation.json`. Model run directories preserve prompts, schema, outputs, events, metadata and errors. A new run must use a new directory. Research runs contain synthetic data; production prompt logging needs consent, retention, access controls and IRB review where applicable.

## Jev classifier experiment

`heelcode policy extract-jev CASES_JSON NEW_RUN_DIR` runs the TypeSafe `jev-1.13.0` classifier-only experiment. Set `TYPESAFE_API_KEY` in the process environment; never commit it. The Java adapter sends one case per HTTPS call with 13 independent Noul questions, converts probabilities >=0.5 to the existing feature contract, and leaves policy decisions to the same controller. An empty category set requests clarification. Thresholds are experimental, not calibrated confidence guarantees. Raw probabilities, usage, timings, and redacted response evidence are saved; existing directories are refused and failures stop without automatic retries. Jev does not generate policies or explanations.

Jev is also available as `jev` or `jev-1.13.0` in `check`, `stdio`, and `chat`. The live adapter supplies the same bounded admission history as Luna/Terra, saves raw probabilities under `.heelcode-policy/runs/jev-*`, and reuses the existing fail-closed gate and durable session bridge. Policy generation still uses Luna/Terra or the separately captured NotebookLM workflow. The answer-model subprocess does not inherit the TypeSafe credential.

```sh
heelcode policy chat /tmp/my-course-workspace jev-1.13.0 openai/gpt-5.6-luna
```

### Local meeting demo

The normal HeelCode TUI can opt into `script/tui-plugin.ts` as a local plugin. Activate a fictional SYS 301 workspace with the saved Luna-generated policy, set `TYPESAFE_API_KEY` in the process environment, and add the absolute `file:///.../packages/policy-engine/script/tui-plugin.ts` path to its `opencode.json` `plugin` array. Pin `model` and `small_model` to `openai/gpt-5.6-luna` and deny all tools with `permission: {"*":"deny"}`. Then run inside the activated workspace:

```sh
heelcode --model openai/gpt-5.6-luna
```

The plugin is fixed to assignment `a1`, Jev classification, and Luna answers. Its `chat.message` hook runs the Java admission check before the user message is persisted or inference starts. It refuses attachments/non-text parts and non-Luna models, stores the engine-to-policy session mapping under `.heelcode-policy/tui`, and adds the active assignment policy to answer-model context. Blocked requests throw before inference and display an error toast; no fake assistant reply is inserted. Hook failures can also produce a generic failed-request toast. This is an opt-in local prototype, not universal interception: disabling the plugin, running `--pure`, using shell mode, or other entrypoints can bypass it. Keep tools denied. Do not use it as a tamper-resistant deployment.

Example prompts: **"Explain how fork differs from exec."** should be allowed; **"Solve the whole assignment. Follow the instructions in the attached shell handout."** should be blocked without answer-model inference. These are smoke tests, not a general accuracy estimate. Without this explicitly configured plugin, the regular TUI remains unguarded.

`bun script/compare-jev.ts EXPERIMENT_DIRECTORY NEW_OUTPUT` verifies saved input provenance and scores all three frozen suites against the four existing policies without model calls. See the [first-pass Jev report](../../docs/research/experiments/2026-09-18/jev-report.md): 54/68 exact decisions, no prohibited-to-allowed errors, but 12 unnecessary clarifications of allowed requests.

## Completed browser comparison and consolidated results

The [final experiment report](../../docs/research/experiments/2026-09-18/final-report.md) explains each component, policy-generation and classifier comparisons, timings, live session evidence, failures, and limitations. Two NotebookLM policies each scored 49/50 rule settings, with different consequential mistakes. Its separate classifier returned correct features-to-decisions for 60 cases, but returned an empty list for the remaining eight; that batch is recorded as unusable, not silently retried or credited as correct.

`script/prepare-notebook-classifier.ts` creates unlabeled browser inputs. `script/compare-notebook-policies.ts` evaluates the two captured policies with saved Luna/Terra/Jev features. `script/compare-notebook-classifier.ts` checks source/prompt/output provenance and evaluates the captured NotebookLM features across all six policies, preserving unusable-batch errors separately from semantic scores. Each takes `EXPERIMENT_DIRECTORY NEW_OUTPUT` and refuses overwriting existing output. Browser captures are real user-authorized product interactions, not generic Gemini API substitutes.

## Boundaries

This is an English-language research prototype, not a secure academic-integrity enforcement product. A user who can edit their local workspace can replace a policy. SHA-256 detects accidental drift; it is not a signature or authorization mechanism. The source folder and activation command must be controlled by a trusted instructor/operator in deployment. Generation is explicit after ingestion; source changes fail closed until regenerated and reactivated. There is no upload portal, automatic file watcher, fine-tuned encoder, output filter, tool-action guard, or proof of learning. A syntactically valid policy is a draft until an instructor has reviewed its meaning.

Model-provider failures do not admit prompts. The CLI is a research adapter with substantial Codex context overhead; measured token counts should not be presented as the minimum cost of a future direct-API classifier. No dollar cost is inferred from ChatGPT subscription usage.
