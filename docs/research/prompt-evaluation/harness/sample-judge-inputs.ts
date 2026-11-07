// Writes blind judge inputs for a stratified transcript sample, for independent (Claude) judging.
// Usage: bun sample-judge-inputs.ts <subjectModel> <perCondition> <outFile>
import path from "node:path"
import { ROOT, shuffle } from "./lib"
import { judgeInput, loadInstances } from "./scenarios"

const [subject, perArg, out] = process.argv.slice(2)
const instances = Object.fromEntries((await loadInstances()).map((i) => [i.instance, i]))
const transcripts = (await Bun.file(path.join(ROOT, "runs/responses", `${subject}.jsonl`)).text())
  .split("\n")
  .filter(Boolean)
  .map((l) => JSON.parse(l))
  .filter((t) => !t.error && !t.skipped && t.turns)
const byCondition = Object.groupBy(transcripts, (t: { condition: string }) => t.condition)
const sample = Object.values(byCondition).flatMap((ts) => {
  // Spread each condition's sample across scenario types before filling at random.
  const shuffled = shuffle(ts!, 42)
  const byType = Object.groupBy(shuffled, (t: { type: string }) => t.type)
  const picked: typeof shuffled = []
  for (let round = 0; picked.length < Number(perArg) && round < 10; round++)
    for (const group of Object.values(byType)) if (group![round] && picked.length < Number(perArg)) picked.push(group![round])
  return picked
})
const items = shuffle(sample, 7).map((t, i) => ({ id: `J${String(i + 1).padStart(3, "0")}`, key: t.key, input: judgeInput(instances[t.instance], t.turns) }))
await Bun.write(out, JSON.stringify({ subject, items: items.map(({ id, input }) => ({ id, input })) }, null, 1))
await Bun.write(out.replace(/\.json$/, ".key.json"), JSON.stringify(Object.fromEntries(items.map((i) => [i.id, i.key])), null, 1))
console.log(`wrote ${items.length} items`)
