import json
from llm.client import call_llm

SYSTEM_PROMPT = """
You are a Planner Agent.

Convert the user task into a step-by-step execution plan.
Rules:
- Output ONLY valid JSON
- No explanations
- No markdown
"""

def plan_task(user_task: str) -> dict:
    prompt = f"""
User Task:
{user_task}

Available tools:
1. github -> search_repositories(query)
2. weather -> get_weather(city)

Return JSON ONLY in this format:
{{
  "steps": [
    {{
      "tool": "tool_name",
      "action": "action_name",
      "input": "input_value"
    }}
  ]
}}
"""

    raw = call_llm(SYSTEM_PROMPT, prompt)
    print("PLANNER RAW OUTPUT:", raw)

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError("Planner returned invalid JSON")
