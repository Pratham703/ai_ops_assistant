

---

# AI Operations Assistant

An AI Operations Assistant that accepts a natural-language task, plans execution steps using agents, invokes real external APIs, and returns a structured response.
The system runs locally and demonstrates agent-based reasoning, LLM usage, and API integrations.

---

## Objective

Build a system that:

* Accepts natural-language tasks
* Uses a multi-agent architecture (Planner, Executor, Verifier)
* Integrates real third-party APIs
* Produces structured end-to-end results
* Runs locally on localhost

---

## Core Capabilities

* Multi-agent design (Planner, Executor, Verifier)
* LLM-powered reasoning with structured outputs
* Integration with multiple real APIs
* Graceful handling of API failures
* Runnable locally via FastAPI

---

## Architecture Overview

### High-Level Flow

1. User submits a natural-language task via API.
2. Planner Agent converts the task into a structured JSON plan.
3. Executor Agent executes plan steps and calls required tools (APIs).
4. Verifier Agent validates results, handles partial failures, and formats the final output.

---

## Agents

| Agent    | Responsibility                                         |
| -------- | ------------------------------------------------------ |
| Planner  | Converts user input into a step-by-step execution plan |
| Executor | Executes plan steps and calls external APIs            |
| Verifier | Validates completeness and formats the final response  |

---

## Integrated APIs

* **GitHub API**

  * Searches repositories
  * Fetches star counts and repository metadata

* **OpenWeather API**

  * Fetches real-time weather data by city

* **LLM Provider (Groq)**

  * Used for planning and verification

---

## Project Structure

```
ai_ops_assistant/
├── agents/
│   ├── planner.py
│   ├── executor.py
│   └── verifier.py
├── tools/
│   ├── github_tool.py
│   └── weather_tool.py
├── llm/
│   └── client.py
├── main.py
├── requirements.txt
├── .env
└── README.md
```

---

## Cloning the Repository

```bash
git clone https://github.com/<your-username>/ai_ops_assistant.git
cd ai_ops_assistant
```

---

## Environment Configuration

The project uses a `.env` file for configuration.
The `.env` file is committed with empty values and must be filled before running.

### `.env` format

```env
GROQ_API_KEY=
GITHUB_TOKEN=
OPENWEATHER_API_KEY=
```

### Creating API Keys

* **Groq API Key**
  [https://console.groq.com/home](https://console.groq.com/home)

* **OpenWeather API Key**
  [https://openweathermap.org/](https://openweathermap.org/)

* **GitHub Personal Access Token**
  [https://github.com/settings/personal-access-tokens](https://github.com/settings/personal-access-tokens)

---

## Running the Project Locally

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Update environment variables

Open the `.env` file in the project directory and add valid API keys after the equals sign.

### 3. Start the server

```bash
python -m uvicorn main:app
```

### 4. Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Example Prompts

* Find top 3 Python GitHub repositories and tell me the weather in Delhi
* What is the weather in Mumbai today?
* Find popular JavaScript GitHub repositories
* Show trending repositories and report Bangalore weather

---

## Error Handling and Graceful Fallback

* External API failures do not crash the system
* Partial results are returned when available
* Errors are returned in a structured and readable format

Example error response:

```json
{
  "status": "failed",
  "error": "Invalid API key",
  "city": "delhi"
}
```

---

## Known Limitations

* Retry logic is not implemented
* API responses are not cached
* Tool execution is sequential

---

## Possible Improvements

* Retry logic with exponential backoff
* Caching API responses
* Parallel tool execution
* Cost tracking per request

---

## Summary

This project demonstrates:

* Agent-based system design
* Structured LLM reasoning
* Real-world API integrations
* Stable local execution with graceful failure handling


---

