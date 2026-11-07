// Blind LLM judge for Study 3 transcripts. The judge never sees the condition name.
// Usage: bun judge.ts <subjectModel> <judgeModel> [basePort] [concurrency]
import path from "node:path"
import { ROOT, call, deleteSession, parseJSON, runJobs, startPool } from "./lib"
import { judgeInput, loadInstances } from "./scenarios"

const [subject, judgeModel, portArg, concArg] = process.argv.slice(2)
if (!subject || !judgeModel) throw new Error("usage: judge.ts subjectModel judgeModel [port] [concurrency]")
const instances = Object.fromEntries((await loadInstances()).map((i) => [i.instance, i]))
type Transcript = { key: string; condition: string; instance: string; turns: { student: string; gold: { decision: string }; reply: string }[]; error?: string; skipped?: string }
const transcripts = (await Bun.file(path.join(ROOT, "runs", "responses", `${subject}.jsonl`)).text())
  .split("\n")
  .filter(Boolean)
  .map((l) => JSON.parse(l) as Transcript)
  .filter((t) => !t.error && !t.skipped && t.turns)
const jobs = transcripts.map((t) => ({ key: t.key, transcript: t }))
const concurrency = Number(concArg ?? 8)
const pool = await startPool(Number(portArg ?? 4800), concurrency, "medium")
try {
  await runJobs(jobs, path.join(ROOT, "runs", "judgments", `${subject}.by.${judgeModel}.jsonl`), concurrency, async (job, worker) => {
    const t = job.transcript
    const result = await call(pool.servers[worker].url, {
      agent: "jdg-rubric",
      model: judgeModel,
      variant: "medium",
      text: judgeInput(instances[t.instance], t.turns),
    })
    void deleteSession(pool.servers[worker].url, result.session)
    if (result.error) return { error: result.error }
    const parsed = parseJSON(result.text)
    if (!parsed) return { error: "empty output: unparseable judge reply", raw: result.text.slice(0, 500) }
    return { condition: t.condition, instance: t.instance, judgment: parsed, ms: result.ms }
  })
} finally {
  pool.stop()
}
