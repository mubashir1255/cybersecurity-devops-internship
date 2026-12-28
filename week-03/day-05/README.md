# Week 3, Day 5 — Python for Ops and Security

Lab completed on 28 December 2026 using Python 3.12.3 on Zorin OS.

- Parsed a synthetic SSH log and counted failed attempts by IP.
- Used `argparse` to select the log and set a failure threshold.
- Exported counts to JSON and verified that YAML loaded back to the same data.
- Fetched public repository metadata from GitHub's REST API.

## Reproduce the lab

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python log_analyzer.py auth-sample.log --min-failures 2 --json-output failed-logins.json
python convert_report.py
python github_api_demo.py
```

The fixture yields two failures from `192.0.2.10` at threshold 2 and no result at threshold 3. The YAML comparison returned `True`. The API exercise returned HTTP 200 for `octocat/Spoon-Knife` with default branch `main`.

## Screenshot evidence

- [01 sample auth log](screenshots/01-sample-auth-log.webp)
- [02 failed login count](screenshots/02-failed-login-count.webp)
- [03 argparse](screenshots/03-argparse.webp)
- [04 json export](screenshots/04-json-export.webp)
- [05 yaml conversion](screenshots/05-yaml-conversion.webp)
- [06 github rest api](screenshots/06-github-rest-api.webp)
