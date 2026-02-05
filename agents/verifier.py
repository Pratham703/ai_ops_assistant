import json
from llm.client import call_llm

SYSTEM_PROMPT = """
You are a Verifier Agent.

Validate execution results.
Rules:
- Return ONLY valid JSON
- No explanations
- No markdown
"""

def verify(task: str, raw_results: list) -> dict:
    prompt = f"""
User Task:
{task}

Execution Results:
{raw_results}

Return final structured JSON ONLY.
"""

    raw = call_llm(SYSTEM_PROMPT, prompt)
    print("VERIFIER RAW OUTPUT:", raw)

    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {
            "task": task,
            "results": raw_results,
            "note": "Verifier returned non-JSON output"
        }
