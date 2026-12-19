# Week 3, Day 4 · Python disk health check

Friday, 18 December 2026

I built `health_check.py` to read a disk usage percentage from a text file and flag values above 80%. With the sample input of `92`, the script wrote an alert for `lab-server`.

## Python environment

I created a virtual environment with `python3 -m venv .venv` and activated it with `source .venv/bin/activate`. I used `command -v python` to confirm that the shell was using `.venv/bin/python`. The environment ran **Python 3.12.3** with **pip 24.0**. The script used only built-in Python features.

[01 · Virtual environment and Python version](screenshots/01-python-virtual-environment.png) · [02 · pip version and package list](screenshots/02-pip-version.png)

## Server data and threshold function

I used a string for the server name (`"lab-server"`), an integer for disk usage, a float for CPU load (`0.85`), and a Boolean for online status (`True`). A list held the services (`ssh` and `nginx`), and a dictionary stored the disk limit as `{"disk": 80}`.

```python
def is_disk_above_threshold(used_percent, limit_percent):
    return used_percent > limit_percent
```

The function returned `False` at 72% and `True` at 92%. I also checked the boundary. Exactly 80% returned `False` because the comparison uses `>`.

[03 · Server values](screenshots/03-server-data-types.png) · [04 · Function results at 72% and 92%](screenshots/04-threshold-function.png)

## Reading the input and writing the report

The script reads `disk_usage.txt` from the current working directory, strips whitespace, and converts the remaining text to an integer. It compares that number with `thresholds["disk"]` and overwrites `health_report.txt` on each successful run.

With `92` in the input file, the report contained these three lines.

```text
Server: lab-server
Disk used: 92%
Disk above threshold: True
```

[05 · Input file and console output](screenshots/05-disk-usage-input.png) · [06 · Writing and checking the report](screenshots/06-health-report.png)

## Handling input errors

| Test | Exception caught | Message |
| --- | --- | --- |
| [07 · Entered `unknown`](screenshots/07-invalid-input.png) | `ValueError` | `Error: disk usage must be a whole number.` |
| [08 · Ran from an empty directory](screenshots/08-missing-file.png) | `FileNotFoundError` | `Error: disk_usage.txt is missing.` |

Both errors stop the script before it opens the report for writing. Any existing report still reflects the last successful run.
