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
