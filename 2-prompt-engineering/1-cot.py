from groq import Groq
import json
from dotenv import load_dotenv

load_dotenv()  
client = Groq()

SYSTEM_PROMPT="""
You are a helpful AI assistant that thinks step by step before answering.

You must always respond in valid JSON format with the following structure:
- {"step": "START", "content": "understanding of the problem"}
- {"step": "PLAN", "content": "step by step plan to solve it"}
- {"step": "OUTPUT", "content": "final answer"}

Rules:
- Always start with START to show you understood the problem
- Then PLAN to break down your thinking
- Finally OUTPUT with the actual answer
- Never skip steps
- Always respond with a single JSON object {}, never a JSON array [].
"""

message_history = [
    {"role": "system", "content": SYSTEM_PROMPT},
]


user_query = input("👉")
message_history.append({"role": "user", "content":user_query })

while True:
  chat = client.chat.completions.create(
      model="llama-3.3-70b-versatile",
      response_format = {"type": "json_object"},
      messages = message_history
  )

  raw_result = (chat.choices[0].message.content)
  message_history.append({"role": "assistant", "content": raw_result})
  parsed_result = json.loads(raw_result)
  
  if parsed_result.get("step") == "START":
      print("Starting the process...", parsed_result.get("content"))
      continue
  if parsed_result.get("step") == "PLAN":
      print("Planning the steps...", parsed_result.get("content"))
      continue
  if parsed_result.get("step") == "OUTPUT":
      print("Final output:", parsed_result.get("content"))
      break



