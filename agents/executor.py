from tools.github_tool import search_repositories
from tools.weather_tool import get_weather

def execute_plan(plan: dict):
    results = []

    for step in plan.get("steps", []):
        tool = step["tool"]
        action = step["action"]
        input_value = step["input"]

        if tool == "github" and action == "search_repositories":
            results.append(search_repositories(input_value))

        elif tool == "weather" and action == "get_weather":
            results.append(get_weather(input_value))

    return results
