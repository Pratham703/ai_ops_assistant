import os
import requests

def search_repositories(query: str):
    token = os.getenv("GITHUB_TOKEN")
    headers = {"Authorization": f"token {token}"} if token else {}

    url = (
        "https://api.github.com/search/repositories"
        f"?q={query}&sort=stars&order=desc"
    )

    response = requests.get(url, headers=headers)
    data = response.json()

    if response.status_code != 200:
        return {"error": "GitHub API request failed"}

    return [
        {
            "name": repo["name"],
            "stars": repo["stargazers_count"],
            "url": repo["html_url"]
        }
        for repo in data.get("items", [])[:3]
    ]
