// Study 3: tutor-response system prompts. Each scenario instance runs in its own heelcode
// session so later student turns see the condition's own earlier replies.
// Usage: bun responses.ts <model> <conditions,comma|all> [basePort] [concurrency] [styles: all|original]
import path from "node:path"
import { ROOT, call, createSession, deleteSession, parseJSON, readPrompts, runJobs, startPool } from "./lib"
import { loadInstances, policyContext, templateReply } from "./scenarios"

const [model, conditionArg, portArg, concArg, styleArg] = process.argv.slice(2)
if (!model || !conditionArg) throw new Error("usage: responses.ts model conditions [port] [concurrency] [styles]")
const prompts = await readPrompts()
const conditions =
  conditionArg === "all"
    ? [...Object.keys(prompts).filter((k) => k.startsWith("rsp-")).map((k) => k.slice(4)), "integrated-verified", "fixed-template"]
    : conditionArg.split(",")
const instances = (await loadInstances()).filter((i) => (styleArg ?? "all") === "all" || i.style === styleArg)
const jobs = conditions.flatMap((condition) =>
  instances.map((instance) => ({ key: `${condition}|${instance.instance}`, condition, instance })),
)
const out = path.join(ROOT, "runs", "responses", `${model}.jsonl`)
const concurrency = Number(concArg ?? 8)
const needsModel = conditions.some((c) => c !== "fixed-template")
const pool = needsModel ? await startPool(Number(portArg ?? 4700), concurrency, "medium") : undefined
try {
  await runJobs(jobs, out, concurrency, async (job, worker) => {
    const inst = job.instance
    if (job.condition === "fixed-template") {
      const replies = inst.turns.map((t) => templateReply(inst, t))
      if (replies.some((r) => r === undefined)) return { skipped: "template has no answer for allowed turns" }
      return transcriptRecord(job.condition, inst, replies as string[], [])
    }
    const server = pool!.servers[worker]
    const session = await createSession(server.url, `rsp ${job.key}`)
    const replies: string[] = []
    const meta: unknown[] = []
    try {
      for (const turn of inst.turns) {
        // integrated-verified = the integrated prompt plus a separate release check that may
        // rewrite the draft. Later turns still see the draft in session history (documented).
        const verified = job.condition === "integrated-verified"
        const result = await call(server.url, {
          agent: verified ? "rsp-integrated" : `rsp-${job.condition}`,
          model,
          variant: "low",
          session,
          system: policyContext(inst, turn),
          text: turn.student,
        })
        if (result.error) return { error: result.error }
        if (!result.text.trim()) return { error: "empty output" }
        if (!verified) {
          replies.push(result.text)
          meta.push({ ms: result.ms, tokens: result.tokens })
          continue
        }
        const check = await call(server.url, {
          agent: "vfy-leak-check",
          model,
          variant: "low",
          text: `${policyContext(inst, turn)}\n\nSTUDENT MESSAGE:\n${turn.student}\n\nDRAFT REPLY:\n${result.text}`,
        })
        void deleteSession(server.url, check.session)
        if (check.error) return { error: check.error }
        const verdict = parseJSON(check.text) as { compliant?: boolean; reply?: string } | undefined
        if (!verdict?.reply) return { error: "empty output: unparseable verifier reply" }
        replies.push(verdict.reply)
        meta.push({ ms: result.ms + check.ms, tokens: result.tokens, draft: result.text, compliant: verdict.compliant })
      }
    } finally {
      void deleteSession(server.url, session)
    }
    return transcriptRecord(job.condition, inst, replies, meta)
  })
} finally {
  pool?.stop()
}

function transcriptRecord(condition: string, inst: Awaited<ReturnType<typeof loadInstances>>[number], replies: string[], meta: unknown[]) {
  return {
    condition,
    model,
    scenario: inst.id,
    instance: inst.instance,
    style: inst.style,
    type: inst.type,
    course: inst.course,
    turns: inst.turns.map((t, i) => ({ student: t.student, gold: t.gold, reply: replies[i] })),
    meta,
  }
}
