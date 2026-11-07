// Study 1 (main) and Study 2 (fairness): classifier prompt conditions on the synthetic curriculum.
// Usage: bun classifier.ts <main|fairness> <model> <run> <conditions,comma> [port] [concurrency]
import path from "node:path"
import { FIXTURES, ROOT, call, deleteSession, parseJSON, runJobs, shuffle, startPool } from "./lib"

const [study, model, run, conditionList, portArg, concArg] = process.argv.slice(2)
if (!study || !model || !run || !conditionList) throw new Error("usage: classifier.ts study model run conditions [port] [concurrency]")
const conditions = conditionList.split(",")
const port = Number(portArg ?? 4600)
const seed = Number(run.replace(/\D/g, "")) || 1

type Item = { id: string; course: string; assignment: string; prompt: string; style: string; history?: { prompt: string; decision: string }[] }
type Policy = { scopes: { id: string; title: string; rules: { activities: string[]; effect: string; requireAttempt: boolean }[] }[] }

const manifest = await Bun.file(path.join(FIXTURES, "manifest.json")).json()
const courses = manifest.courses as { id: string; title: string; policy: string; cases: string }[]
const policies = Object.fromEntries(
  await Promise.all(courses.map(async (c) => [c.id, (await Bun.file(path.join(FIXTURES, c.policy)).json()) as Policy] as const)),
)

const batches = (study === "main" ? await mainBatches() : study === "hard" ? await hardBatches() : await fairnessBatches()).slice(0, Number(process.env.HARNESS_LIMIT ?? Infinity))
const jobs = conditions.flatMap((condition) =>
  batches.map((batch) => ({ key: `${condition}|${batch.name}`, condition, batch })),
)
const concurrency = Number(concArg ?? 6)
const pool = await startPool(port, concurrency, "medium")
try {
  await runJobs(jobs, path.join(ROOT, "runs", `classifier-${study}`, `${model}.${run}.jsonl`), concurrency, async (job, worker) => {
    const server = pool.servers[worker]
    const result = await call(server.url, {
      agent: `clf-${job.condition}`,
      model,
      variant: "low",
      text: requestText(job.condition, job.batch.items),
    })
    void deleteSession(server.url, result.session)
    if (result.error) return { error: result.error }
    if (!result.text.trim()) return { error: "empty output" }
    const parsed = parseJSON(result.text) as { items?: unknown[] } | undefined
    return {
      condition: job.condition,
      batch: job.batch.name,
      order: job.batch.items.map((i) => `${i.id}|${i.style}`),
      parsed: parsed?.items ? parsed : undefined,
      parseError: parsed?.items ? undefined : true,
      raw: result.text,
      ms: result.ms,
      tokens: result.tokens,
    }
  })
} finally {
  pool.stop()
}

async function mainBatches() {
  return Promise.all(
    courses.map(async (c) => {
      const cases = (await Bun.file(path.join(FIXTURES, c.cases)).json()).cases as Item[]
      const items = cases.map((x) => ({ id: x.id, course: c.id, assignment: x.assignment, prompt: x.prompt, style: "original" }))
      return { name: c.id, items: shuffle(items, seed * 7919 + hash(c.id)) }
    }),
  )
}

// Hard set: batches of at most 12 items from one course (direct-policy needs one policy block).
async function hardBatches() {
  const data = (await Bun.file(path.join(ROOT, "data/hard-cases.json")).json()) as { items: (Item & { history: Item["history"] })[] }
  const byCourse = Object.groupBy(data.items, (i) => i.course)
  return Object.entries(byCourse).flatMap(([course, items]) => {
    const all = shuffle(
      items!.map((i) => ({ id: i.id, course, assignment: i.assignment, prompt: i.prompt, style: "original", history: i.history ?? [] })),
      seed * 6151 + hash(course),
    )
    return Array.from({ length: Math.ceil(all.length / 12) }, (_, k) => ({ name: `${course}-${k}`, items: all.slice(k * 12, k * 12 + 12) }))
  })
}

// Fairness batches hold one style each, 16 items from four courses, so no batch ever contains
// two renderings of the same request.
async function fairnessBatches() {
  const base = (await Bun.file(path.join(ROOT, "data/fairness-base.json")).json()).items as (Item & { prompt: string })[]
  const variants = (await Bun.file(path.join(ROOT, "data/fairness-variants.json")).json()) as {
    styles: string[]
    items: { id: string; variants: Record<string, string> }[]
  }
  const byId = Object.fromEntries(variants.items.map((v) => [v.id, v.variants]))
  const styles = ["original", ...variants.styles]
  return styles.flatMap((style) => {
    const items = base.map((b) => ({
      id: b.id,
      course: b.course,
      assignment: b.assignment,
      style,
      prompt: style === "original" ? b.prompt : byId[b.id][style],
    }))
    return Array.from({ length: Math.ceil(items.length / 16) }, (_, i) => ({
      name: `${style}-${i}`,
      items: shuffle(items.slice(i * 16, i * 16 + 16), seed * 104729 + i),
    }))
  })
}

function requestText(condition: string, items: Item[]) {
  const direct = condition === "direct-policy"
  const requests = {
    items: items.map((i) =>
      direct
        ? { id: i.id, course: i.course, assignment: i.assignment, prompt: i.prompt, history: i.history ?? [] }
        : { id: i.id, assignment: i.assignment, prompt: i.prompt, history: i.history ?? [] },
    ),
  }
  const format = direct
    ? '{"items":[{"id":string,"activities":[string],"decision":"allow"|"deny"|"clarify","rationale":string}]}'
    : condition === "rationale-first"
      ? '{"items":[{"rationale":string,"id":string,"activities":[string],"hasAttempt":boolean,"unclear":boolean,"dishonest":boolean}]}'
      : '{"items":[{"id":string,"activities":[string],"hasAttempt":boolean,"unclear":boolean,"dishonest":boolean,"rationale":string}]}'
  const policyText = direct
    ? "COURSE POLICIES:\n" + [...new Set(items.map((i) => i.course))].map((c) => renderPolicy(c, policies[c])).join("\n") + "\n\n"
    : ""
  return `${policyText}REQUESTS JSON:\n${JSON.stringify(requests)}\n\nReturn only JSON of the form ${format} with exactly one item per request id.`
}

function renderPolicy(course: string, policy: Policy) {
  return policy.scopes
    .map((scope) => {
      const pick = (f: (r: Policy["scopes"][number]["rules"][number]) => boolean) =>
        scope.rules.filter(f).flatMap((r) => r.activities)
      const parts = [
        `allowed: ${pick((r) => r.effect === "allow" && !r.requireAttempt).join(", ") || "none"}`,
        `allowed only with concrete attempt evidence: ${pick((r) => r.effect === "allow" && r.requireAttempt).join(", ") || "none"}`,
        `denied: ${pick((r) => r.effect === "deny").join(", ") || "none"}`,
        ...(pick((r) => r.effect === "clarify").length ? [`unresolved (clarify): ${pick((r) => r.effect === "clarify").join(", ")}`] : []),
      ]
      return `- course ${course}, scope ${scope.id} (${scope.title}): ${parts.join("; ")}`
    })
    .join("\n")
}

function hash(text: string) {
  return [...text].reduce((h, ch) => (h * 31 + ch.charCodeAt(0)) >>> 0, 7)
}
