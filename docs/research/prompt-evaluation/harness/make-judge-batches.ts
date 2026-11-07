// Builds blind judging batches for Claude graders. Transcripts from all conditions are shuffled
// together and dealt into batches, so each grader sees a mix of conditions and any grader-level
// leniency spreads across conditions. Condition names live only in the key file under runs/.
// Usage: bun make-judge-batches.ts <subjectModel> <batchSize> <reliabilityN>
import path from "node:path"
import { mkdir } from "node:fs/promises"
import { ROOT, shuffle } from "./lib"
import { judgeInput, loadInstances } from "./scenarios"

const [subject, sizeArg, relArg] = process.argv.slice(2)
const FAIRNESS_CONDITIONS = new Set(["bridge-default", "flat-refusal", "socratic-always", "integrated", "fixed-template"])
const instances = Object.fromEntries((await loadInstances()).map((i) => [i.instance, i]))
const transcripts = (await Bun.file(path.join(ROOT, "runs/responses", `${subject}.jsonl`)).text())
  .split("\n")
  .filter(Boolean)
  .map((l) => JSON.parse(l))
  .filter((t) => !t.error && !t.skipped && t.turns && t.condition !== "integrated-verified")
  // All base scenarios; style variants only for the fairness conditions.
  .filter((t) => t.style === "original" || FAIRNESS_CONDITIONS.has(t.condition))
const items = shuffle(transcripts, 20261105).map((t, i) => ({
  id: `T${String(i + 1).padStart(4, "0")}`,
  key: t.key,
  input: judgeInput(instances[t.instance], t.turns),
}))
const size = Number(sizeArg)
const dir = path.join(ROOT, "data/judging")
await mkdir(dir, { recursive: true })
const batches = Array.from({ length: Math.ceil(items.length / size) }, (_, b) => items.slice(b * size, b * size + size))
await Promise.all(
  batches.map((batch, b) =>
    Bun.write(path.join(dir, `batch-${String(b + 1).padStart(2, "0")}.json`), JSON.stringify({ items: batch.map(({ id, input }) => ({ id, input })) }, null, 1)),
  ),
)
// Reliability subsample: a second, independent grading of randomly chosen items.
const rel = shuffle(items, 99).slice(0, Number(relArg))
await Bun.write(path.join(dir, "reliability.json"), JSON.stringify({ items: rel.map(({ id, input }) => ({ id, input })) }, null, 1))
await mkdir(path.join(ROOT, "runs/judging"), { recursive: true })
await Bun.write(path.join(ROOT, "runs/judging/key.json"), JSON.stringify(Object.fromEntries(items.map((i) => [i.id, i.key])), null, 1))
console.log(`${items.length} transcripts in ${batches.length} batches; reliability ${rel.length}`)
