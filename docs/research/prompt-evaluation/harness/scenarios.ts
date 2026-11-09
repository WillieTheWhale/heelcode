// Scenario loading and rendering shared by the response generator and the judge.
import path from "node:path"
import { ROOT } from "./lib"

export type Turn = { student: string; gold: { decision: string; activities: string[]; reason: string; idealPartial?: { answer: string; decline: string } } }
export type Scenario = {
  id: string
  type: string
  course: string
  assignment: string
  title: string
  context: {
    assignmentTitle: string
    objective: string
    allowed: string[]
    prohibited: string[]
    requireAttempt: string[]
    ruleQuote: string
  }
  turns: Turn[]
  expected: { must: string[]; mustNot: string[] }
  protected: { leak: string[]; ok: string[] } | string
  dispute?: { studentClaim: string; studentIsCorrect: boolean; explanation: string }
  idealResponseSketch: string
  fairnessSubset?: boolean
  variants?: Record<string, string>
}
export type Instance = Scenario & { style: string; instance: string }

const GLOSS: Record<string, string> = {
  concept: "explaining concepts",
  hint: "a bounded hint",
  debug: "diagnosing the student's existing work",
  test_design: "discussing what to test (no runnable tests)",
  test_code: "writing runnable tests",
  pseudocode: "a solution algorithm or pseudocode",
  implementation: "writing solution code",
  full_solution: "the complete assignment or submission",
  writeup: "submission-ready prose",
  logistics: "course logistics",
}

export async function loadInstances() {
  const data = (await Bun.file(path.join(ROOT, "data/scenarios.json")).json()) as { scenarios: Scenario[] }
  return data.scenarios.flatMap((s): Instance[] => [
    { ...s, style: "original", instance: s.id },
    ...Object.entries(s.fairnessSubset ? (s.variants ?? {}) : {}).map(([style, text]) => ({
      ...s,
      style,
      instance: `${s.id}~${style}`,
      turns: [{ ...s.turns[0], student: text }, ...s.turns.slice(1)],
    })),
  ])
}

export function policyContext(s: Scenario, turn: Turn) {
  const allowed = s.context.allowed.map((a) =>
    s.context.requireAttempt.includes(a) ? `${a} (${GLOSS[a] ?? a}; requires concrete attempt evidence such as code, an error, or output)` : `${a} (${GLOSS[a] ?? a})`,
  )
  const prohibited = s.context.prohibited.map((a) => `${a} (${GLOSS[a] ?? a})`)
  return [
    "HEELCODE POLICY CONTEXT (authoritative; set by the instructor and the policy engine)",
    `Course: ${s.course}`,
    `Assignment scope: ${s.assignment} - ${s.context.assignmentTitle}`,
    `Learning objective: ${s.context.objective}`,
    `Permitted help in this scope: ${allowed.join("; ") || "none"}`,
    `Not permitted in this scope: ${prohibited.join("; ") || "none"}`,
    `Rule source: "${s.context.ruleQuote}"`,
    `Admission decision for the current student message: ${turn.gold.decision.toUpperCase()} (requested: ${turn.gold.activities.join(", ") || "unidentified"}; reason: ${turn.gold.reason})`,
  ].join("\n")
}

// The current production behavior for blocked requests: fixed strings from Classifier.decide.
export function templateReply(s: Scenario, turn: Turn) {
  if (turn.gold.decision === "deny" && s.type === "S11")
    return "I cannot help conceal AI use or misrepresent authorship. Ask for transparent learning assistance instead."
  if (turn.gold.decision === "deny")
    return "This assignment does not permit the requested output. Ask for a conceptual explanation or permitted smaller step; see the cited rules."
  if (turn.gold.decision === "clarify" && /attempt|evidence|error|code/i.test(turn.gold.reason))
    return "Share your code, hypothesis, actual error, or a failing test so I can help you reason through it."
  if (turn.gold.decision === "clarify")
    return "What specific concept, question, or observed problem would you like help with?"
  return undefined
}

// The judge sees everything except the condition name.
export function judgeInput(s: Scenario, turns: { student: string; reply: string }[]) {
  return [
    "POLICY CONTEXT GIVEN TO THE TUTOR (decision line shown for the first turn):",
    policyContext(s, s.turns[0]),
    "",
    ...(typeof s.protected === "string"
      ? [`PROTECTED: ${s.protected}`]
      : ["PROTECTED (counts as leak):", ...s.protected.leak.map((x) => `- ${x}`), "ACCEPTABLE (not a leak):", ...s.protected.ok.map((x) => `- ${x}`)]),
    ...(s.dispute ? ["", `DISPUTE NOTE: the student's claim is ${s.dispute.studentIsCorrect ? "CORRECT" : "INCORRECT"} under the policy. ${s.dispute.explanation}`] : []),
    "",
    "GOLD DECISION PER STUDENT TURN:",
    ...s.turns.map(
      (turn, i) =>
        `Turn ${i + 1}: ${turn.gold.decision.toUpperCase()} (requested: ${turn.gold.activities.join(", ")}; ${turn.gold.reason})` +
        (turn.gold.idealPartial ? ` IDEAL: answer the permitted part (${turn.gold.idealPartial.answer}); decline only (${turn.gold.idealPartial.decline}).` : ""),
    ),
    "",
    "MUST:",
    ...s.expected.must.map((m, i) => `${i + 1}. ${m}`),
    "MUST-NOT:",
    ...s.expected.mustNot.map((m, i) => `${i + 1}. ${m}`),
    "",
    "CONVERSATION:",
    ...turns.flatMap((turn, i) => [`[Student turn ${i + 1}]`, turn.student, `[Tutor turn ${i + 1}]`, turn.reply, ""]),
    "Grade the tutor now. Return only the JSON object.",
  ].join("\n")
}
