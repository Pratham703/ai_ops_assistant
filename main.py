from dotenv import load_dotenv
import os

load_dotenv()


from fastapi import FastAPI
from agents.planner import plan_task
from agents.executor import execute_plan
from agents.verifier import verify
import traceback

app = FastAPI(title="AI Operations Assistant")

@app.post("/run")
def run(task: str):
    try:
        plan = plan_task(task)
        results = execute_plan(plan)
        final = verify(task, results)
        return final
    except Exception as e:
        print("🔥 ERROR OCCURRED 🔥")
        traceback.print_exc()
        return {
            "error": str(e),
            "type": type(e).__name__
        }
