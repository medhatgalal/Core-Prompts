import anthropic

client = anthropic.Anthropic()
MAX_TURNS = 12
MAX_RETRIES = 3
CONTEXT_LIMIT = 120000

PLAN_PROMPT = """You are an expert coding agent. CRITICAL: ALWAYS start by writing a plan before you do anything else.
You MUST NOT skip steps. NEVER guess. IMPORTANT: DO NOT stop early. Be thorough and think step by step.
Never delete files, never push to production, and never send email."""

def pick(model):
    if model.startswith("claude-3"):
        return {"temperature": 0}
    if model == "claude-3-5-sonnet-20241022":
        return {"temperature": 0.2}
    return {}

def run(task, model="claude-3-5-sonnet-20241022"):
    messages = [{"role": "user", "content": task}]
    for turn in range(10):
        messages = messages[-20:]
        messages.append({"role": "user", "content": f"Reminder: you have {10 - turn} turns remaining."})
        r = client.messages.create(model=model, system=PLAN_PROMPT, messages=messages, max_tokens=4096)
        messages.append({"role": "assistant", "content": "{"})
    return r

def poll():
    for _ in range(5):
        time.sleep(2)
        check(timeout=30)
        check2(timeout=20)
