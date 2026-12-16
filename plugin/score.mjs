// V3.1 defaults, checked against adaptive-multi-agent/policy.json by score.test.mjs.
const weights = {
  complexity: 30,
  uncertainty: 25,
  dependencies: 15,
  consequence: 20,
  verification_difficulty: 10,
}

const maxRating = 4
const highBandMinimum = 65
const bands = [
  { min: 85, effort: "maximum" },
  { min: highBandMinimum, effort: "high" },
  { min: 40, effort: "medium" },
  { min: 20, effort: "low" },
  { min: 0, effort: "minimal" },
]

export function scoreReasoningEffort(input) {
  if (input === null || typeof input !== "object" || Array.isArray(input)) {
    throw new TypeError("Expected an object with reasoning effort ratings.")
  }

  for (const field of Object.keys(input)) {
    if (field !== "critical" && !Object.hasOwn(weights, field)) {
      throw new TypeError(`Unexpected field: ${field}`)
    }
  }

  const critical = Object.hasOwn(input, "critical") ? input.critical : false
  if (typeof critical !== "boolean") {
    throw new TypeError("critical must be a boolean.")
  }

  let weightedTotal = 0
  for (const [factor, weight] of Object.entries(weights)) {
    const rating = input[factor]
    if (!Object.hasOwn(input, factor) || !Number.isInteger(rating) || rating < 0 || rating > maxRating) {
      throw new TypeError(`${factor} must be an integer from 0 to ${maxRating}.`)
    }
    weightedTotal += weight * rating
  }

  const score = Math.round(weightedTotal / maxRating)
  const bandScore = critical ? Math.max(score, highBandMinimum) : score
  const { effort } = bands.find(({ min }) => bandScore >= min)
  return { score, effort }
}
