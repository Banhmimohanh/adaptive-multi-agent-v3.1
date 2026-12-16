import assert from "node:assert/strict"
import { readFileSync } from "node:fs"
import { test } from "node:test"
import { scoreReasoningEffort } from "./score.mjs"

const { adaptive_reasoning: policy } = JSON.parse(
  readFileSync(new URL("../adaptive-multi-agent/policy.json", import.meta.url), "utf8"),
)
const weights = Object.entries(policy.score_weights)
const zeroRatings = Object.fromEntries(weights.map(([factor]) => [factor, 0]))

test("matches the V3.1 policy for every rating combination and all band boundaries", () => {
  let inputs = [{}]
  for (const [factor] of weights) {
    inputs = inputs.flatMap((input) => [0, 1, 2, 3, 4].map((rating) => ({ ...input, [factor]: rating })))
  }

  const scores = new Set()
  const criticalFloor = policy.score_bands.find(({ effort }) => effort === policy.critical_task_floor)
  for (const input of inputs) {
    const weightedSum = weights.reduce((sum, [factor, weight]) => sum + (weight * input[factor]) / 4, 0)
    const score = Math.floor(weightedSum + 0.5)
    const { effort } = policy.score_bands.find(({ min, max }) => min <= score && score <= max)
    assert.deepEqual(scoreReasoningEffort(input), { score, effort }, JSON.stringify(input))

    const criticalInput = { ...input, critical: true }
    const criticalEffort = score < criticalFloor.min ? criticalFloor.effort : effort
    assert.deepEqual(scoreReasoningEffort(criticalInput), { score, effort: criticalEffort }, JSON.stringify(criticalInput))
    scores.add(score)
  }

  for (const { min, max } of policy.score_bands) {
    assert.ok(scores.has(min), `lower boundary ${min} covered`)
    assert.ok(scores.has(max), `upper boundary ${max} covered`)
  }
})

test("critical raises the minimum effort to high without changing the score", () => {
  assert.deepEqual(scoreReasoningEffort({ ...zeroRatings, critical: true }), { score: 0, effort: "high" })
  assert.deepEqual(scoreReasoningEffort({ ...zeroRatings, critical: false }), { score: 0, effort: "minimal" })
})

test("rejects missing ratings and values outside the integer scale", () => {
  for (const [factor] of weights) {
    const incomplete = { ...zeroRatings }
    delete incomplete[factor]
    assert.throws(() => scoreReasoningEffort(incomplete), TypeError, `${factor} missing`)

    for (const rating of [-1, 5, 0.5, "2", null, true, NaN, Infinity]) {
      const input = { ...zeroRatings, [factor]: rating }
      assert.throws(() => scoreReasoningEffort(input), TypeError, `${factor} = ${String(rating)}`)
    }
  }
})

test("rejects non-objects, unknown fields, and non-boolean critical flags", () => {
  for (const input of [null, undefined, [], 0, { ...zeroRatings, typo: 0 }]) {
    assert.throws(() => scoreReasoningEffort(input), TypeError)
  }
  for (const critical of [0, "true", null, undefined]) {
    assert.throws(() => scoreReasoningEffort({ ...zeroRatings, critical }), TypeError)
  }
})
