import { Plugin } from "@opencode/plugin"
import { scoreReasoningEffort } from "./score.mjs"

const rating = { type: "integer", minimum: 0, maximum: 4 } as const
const ratings = {
  complexity: { ...rating, description: "0 = mechanical; 4 = novel or difficult reasoning." },
  uncertainty: { ...rating, description: "0 = inputs are known; 4 = substantial unknowns or contradictions." },
  dependencies: { ...rating, description: "0 = standalone; 4 = many tightly coupled dependencies." },
  consequence: { ...rating, description: "0 = low-impact and reversible; 4 = high-impact or costly error." },
  verification_difficulty: { ...rating, description: "0 = quick deterministic check; 4 = hard to verify." },
}

export default Plugin.define({
  id: "adaptive-multi-agent.reasoning-effort",
  async setup(ctx) {
    await ctx.tool.transform((editor) => {
      editor.add({
        name: "adaptive_reasoning_effort",
        description: "Recommend a V3.1 logical reasoning effort band from five task ratings. Advisory only.",
        input: {
          type: "object",
          properties: {
            ...ratings,
            critical: { type: "boolean", description: "If true, recommend at least high effort." },
          },
          required: Object.keys(ratings),
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { score, effort } = scoreReasoningEffort(input)
          return { content: `Recommended logical effort: ${effort} (score ${score}/100; advisory only).` }
        },
      })
    })
  },
})
