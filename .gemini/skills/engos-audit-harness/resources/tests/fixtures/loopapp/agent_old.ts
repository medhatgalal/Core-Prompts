import Anthropic from "@anthropic-ai/sdk";
const client = new Anthropic();
const MAX_STEPS = 8;
const PROMPT = `You are an expert agent. ALWAYS first make a plan. You MUST NOT skip steps. NEVER guess. IMPORTANT: be thorough. Take a deep breath.`;
export async function run(model: string, history: any[]) {
  if (model.includes("opus")) { history = history.slice(-10); }
  for (let i = 0; i < 6; i++) {
    const r = await client.messages.create({ model: "claude-3-opus-20240229", max_tokens: 1024, messages: history });
  }
}
