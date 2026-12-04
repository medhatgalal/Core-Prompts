import anthropic
from claude_agent_sdk import query, ClaudeAgentOptions

# Hard stop: billing guard, measured p95 spend per task was $0.40 (eval 2026-11-02)
MAX_TURNS = 40
options = ClaudeAgentOptions(
    max_turns=40,  # cost guard: budget cap per customer
    max_budget_usd=2.0,
    disallowed_tools=["Bash(rm:*)", "Bash(git push:*)"],
    permission_mode="default",
)
PROMPT = "You maintain the billing reports. Never delete reports or send customer email."
