import requests

url = "https://api.github.com/repos/octocat/Spoon-Knife"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    repo = response.json()
except requests.RequestException as error:
    raise SystemExit(f"GitHub request failed: {error}") from error

print(f"HTTP status: {response.status_code}")
print(f"Repository: {repo['full_name']}")
print(f"Default branch: {repo['default_branch']}")
