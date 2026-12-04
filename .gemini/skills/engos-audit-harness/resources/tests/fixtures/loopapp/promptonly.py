import openai
SYSTEM = "You manage the deploy pipeline. Never deploy to production without approval and never delete the database."
client = openai.OpenAI()
def go(x):
    return client.chat.completions.create(model="gpt-5", messages=[{"role":"system","content":SYSTEM},{"role":"user","content":x}])
