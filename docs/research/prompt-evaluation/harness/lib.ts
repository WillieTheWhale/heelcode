// Shared harness: runs prompt conditions through a headless `heelcode serve` instance
// authenticated with the user's existing OpenAI (ChatGPT) sign-in.
import path from "node:path"
import { appendFile, mkdir, readdir } from "node:fs/promises"

export const ROOT = path.resolve(import.meta.dir, "..")
export const REPO = path.resolve(ROOT, "../../..")
export const FIXTURES = path.join(REPO, "packages/policy-engine/fixtures/undergraduate")
const SCRATCH =
  process.env.HARNESS_SCRATCH ??
  "/private/tmp/claude-501/-Users-williamkeffer-NerdsInc-Personal-Projects-heelcode/127a2ab5-9381-4e20-97a7-4fb7a867eefa/scratchpad/harness"

export async function readPrompts() {
  const dirs = { clf: "prompts/classifier", rsp: "prompts/response", jdg: "prompts/judge", vfy: "prompts/verifier" }
  const entries = await Promise.all(
    Object.entries(dirs).map(async ([prefix, dir]) => {
      const files = await readdir(path.join(ROOT, dir)).catch(() => [] as string[])
      return Promise.all(
        files
          .filter((f) => f.endsWith(".txt"))
          .map(async (f) => [`${prefix}-${f.replace(/\.txt$/, "")}`, await Bun.file(path.join(ROOT, dir, f)).text()] as const),
      )
    }),
  )
  return Object.fromEntries(entries.flat())
}

// Starts one isolated server. Global MCP servers are disabled, project/Claude instructions are
// excluded, and every tool is denied so each call is a single text-only model turn.
export async function startServer(port: number, effort = "medium") {
  const prompts = await readPrompts()
  const dir = path.join(SCRATCH, `server-${port}`)
  await mkdir(path.join(dir, "work"), { recursive: true })
  const config = {
    $schema: "https://opencode.ai/config.json",
    permission: { "*": "deny" },
    mcp: {
      playwright: { type: "local", command: ["true"], enabled: false },
      figma: { type: "remote", url: "http://127.0.0.1:1/x", enabled: false },
    },
    provider: { openai: { options: { reasoningEffort: effort, reasoningSummary: "auto", textVerbosity: "medium" } } },
    agent: Object.fromEntries(
      Object.entries(prompts).map(([name, prompt]) => [name, { mode: "primary", prompt, permission: { "*": "deny" } }]),
    ),
  }
  await Bun.write(path.join(dir, "opencode.json"), JSON.stringify(config, null, 2))
  const proc = Bun.spawn(["heelcode", "serve", "--pure", "--port", String(port)], {
    cwd: path.join(dir, "work"),
    env: {
      ...process.env,
      OPENCODE_CONFIG: path.join(dir, "opencode.json"),
      OPENCODE_DISABLE_CLAUDE_CODE: "1",
      OPENCODE_DISABLE_PROJECT_CONFIG: "1",
      OPENCODE_DISABLE_EXTERNAL_SKILLS: "1",
    },
    stdout: "pipe",
    stderr: Bun.file(path.join(dir, "serve.log")),
  })
  const reader = proc.stdout.getReader()
  const decoder = new TextDecoder()
  let seen = ""
  while (!seen.includes("listening on")) {
    const chunk = await reader.read()
    if (chunk.done) throw new Error(`server on ${port} exited: ${seen}`)
    seen += decoder.decode(chunk.value)
  }
  return { url: `http://127.0.0.1:${port}`, stop: () => proc.kill(), agents: Object.keys(prompts) }
}

// Each heelcode server processes one model turn at a time, so parallelism needs several servers.
export async function startPool(basePort: number, size: number, effort = "medium") {
  const servers = await Promise.all(Array.from({ length: size }, (_, i) => startServer(basePort + i, effort)))
  return { servers, stop: () => servers.forEach((s) => s.stop()) }
}

export type CallInput = {
  agent: string
  model: string
  text: string
  system?: string
  variant?: string
  session?: string
}

export type CallResult = {
  text: string
  session: string
  ms: number
  tokens?: unknown
  error?: string
}

export async function createSession(url: string, title: string) {
  const res = await fetch(`${url}/session`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ title }),
  })
  if (!res.ok) throw new Error(`session create ${res.status}: ${await res.text()}`)
  return ((await res.json()) as { id: string }).id
}

export async function deleteSession(url: string, id: string) {
  await fetch(`${url}/session/${id}`, { method: "DELETE" }).catch(() => undefined)
}

export async function call(url: string, input: CallInput): Promise<CallResult> {
  const session = input.session ?? (await createSession(url, "prompt-eval"))
  const started = performance.now()
  const res = await fetch(`${url}/session/${session}/message`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({
      agent: input.agent,
      model: input.model.includes("/")
        ? { providerID: input.model.split("/")[0], modelID: input.model.split("/").slice(1).join("/") }
        : { providerID: "openai", modelID: input.model },
      ...(input.variant ? { variant: input.variant } : {}),
      ...(input.system ? { system: input.system } : {}),
      parts: [{ type: "text", text: input.text }],
    }),
  })
  const ms = Math.round(performance.now() - started)
  if (!res.ok) return { text: "", session, ms, error: `http ${res.status}: ${(await res.text()).slice(0, 500)}` }
  const body = (await res.json()) as {
    info: { tokens?: unknown; error?: { name?: string; data?: { message?: string } } }
    parts: { type: string; text?: string }[]
  }
  const text = body.parts
    .filter((p) => p.type === "text")
    .map((p) => p.text ?? "")
    .join("")
  const error = body.info.error ? `${body.info.error.name}: ${body.info.error.data?.message ?? ""}` : undefined
  return { text, session, ms, tokens: body.info.tokens, error }
}

// Runs jobs with bounded concurrency, appending each result to a JSONL file so a crashed
// run can resume. Transient failures (rate limits, 5xx, empty output) are retried with backoff.
export async function runJobs<J extends { key: string }>(
  jobs: J[],
  out: string,
  concurrency: number,
  work: (job: J, worker: number) => Promise<Record<string, unknown>>,
) {
  await mkdir(path.dirname(out), { recursive: true })
  const file = Bun.file(out)
  const done = new Set(
    (await file.exists())
      ? (await file.text())
          .split("\n")
          .filter(Boolean)
          .map((l) => JSON.parse(l) as { key: string; error?: string })
          .filter((r) => !r.error)
          .map((r) => r.key)
      : [],
  )
  const queue = jobs.filter((j) => !done.has(j.key))
  console.error(`${out}: ${done.size} done, ${queue.length} queued`)
  let completed = 0
  let failures = 0
  const worker = async (index: number) => {
    while (queue.length > 0) {
      const job = queue.shift()!
      const result = await attempt(job, (j) => work(j, index))
      if (result.error) failures++
      await appendFile(out, JSON.stringify({ key: job.key, ...result }) + "\n")
      completed++
      if (completed % 10 === 0) {
        console.error(`${out}: ${completed}/${completed + queue.length} (${failures} failed)`)
      }
      if (failures > 25 && failures > completed / 2) throw new Error("too many failures; stopping")
    }
  }
  await Promise.all(Array.from({ length: concurrency }, (_, i) => worker(i)))
  console.error(`${out}: finished ${completed} (${failures} failed)`)
}

async function attempt<J>(job: J, work: (job: J) => Promise<Record<string, unknown>>) {
  for (const delay of [0, 5_000, 20_000, 60_000, 120_000]) {
    if (delay) await Bun.sleep(delay)
    const result = await work(job).catch((e: unknown) => ({ error: String(e) }))
    const error = (result as { error?: string }).error
    if (!error) return result
    const transient = /rate|limit|429|5\d\d|overloaded|timeout|ECONN|fetch failed|empty/i.test(error)
    if (!transient) return result
    console.error(`retrying after: ${error.slice(0, 200)}`)
  }
  return { error: "exhausted retries" }
}

// Extracts the first JSON object from model text (models occasionally wrap JSON in fences).
export function parseJSON(text: string): unknown {
  const fenced = text.match(/```(?:json)?\s*([\s\S]*?)```/)
  const candidate = fenced ? fenced[1] : text
  const start = candidate.indexOf("{")
  const end = candidate.lastIndexOf("}")
  if (start < 0 || end < start) return undefined
  try {
    return JSON.parse(candidate.slice(start, end + 1))
  } catch {
    return undefined
  }
}

export function shuffle<T>(items: T[], seed: number) {
  const out = [...items]
  let s = seed >>> 0
  const rand = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 2 ** 32)
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1))
    ;[out[i], out[j]] = [out[j], out[i]]
  }
  return out
}
