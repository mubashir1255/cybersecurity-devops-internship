# Week 3, Day 6 — Failed SSH Login Analyzer

This Python CLI counts failed SSH password attempts by source IP. It displays
IPs that meet or exceed a chosen threshold. The included `auth-day6.log` is
synthetic practice data.

## Run the analyzer

```bash
python3 log_analyzer.py auth-day6.log --min-failures 3
```

Expected output:

```text
192.0.2.10: 3 failed attempts
```

Use `--json-output failed-logins.json` to save the filtered counts as JSON.
Run `python3 log_analyzer.py --help` to see all options.

## Run the tests

```bash
python3 -m unittest -v
```

The tests cover counting failures, including an IP that meets the threshold
exactly, and producing no output when no IP qualifies.

## Screenshot evidence

- [01 threshold test](screenshots/01-threshold-test.webp)
- [02 cli tests](screenshots/02-cli-tests.webp)
- [03 readme](screenshots/03-readme.webp)
- [04 checkout guard](screenshots/04-checkout-guard.webp)
- [05 feature branch push](screenshots/05-feature-branch-push.webp)
- [06 pull request](screenshots/06-pull-request.webp)
- [07 review requested](screenshots/07-review-requested.webp)
- [08 pr merged](screenshots/08-pr-merged.webp)

The four project files reached `main` through [PR #6](https://github.com/mubashir1255/cybersecurity-devops-internship/pull/6). GitHub recorded a collaborator review comment before the merge.
