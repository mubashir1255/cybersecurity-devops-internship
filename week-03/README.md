# Week 03 — Scripting & Version Control

**Intern:** Mubashir Fayyaz · **Mentor:** M Moin Ashfaq · Digital Portal Official
**Dates (roadmap):** 29 Nov – 5 Dec 2026

## Day 1 — Bash scripting and cron

**Roadmap day:** Monday 30 Nov 2026 · **Completed:** 3 Dec 2026 · **Status:** Complete
**Machine:** Ubuntu 26.04 VM (`mubashir-VMware20-1`, 192.168.96.129), reached over SSH from Zorin

**Objective:** learn Bash variables, loops, conditionals and functions; write a system health-check script and schedule it with cron.

### Tasks completed

| Task | Command | Result |
|---|---|---|
| Practised Bash basics | `./bash-basics.sh` | Variables, `$(command)`, if/else, for loop and a function all worked; disk 29% |
| Wrote the health-check script | `./health-check.sh` | Disk 29%, memory 31%, load 0.18 on 2 cores; ssh, nginx, vsftpd running → `RESULT: system healthy` |
| Tested failure detection | `sudo systemctl stop nginx` then `./health-check.sh` | `FAIL Service nginx is NOT running` → `RESULT: problems found`, exit code 1 |
| Scheduled with cron | `crontab -e` → `*/2 * * * * .../health-check.sh` | `crontab: installing new crontab` |
| Verified automatic runs | `tail -16 ~/health-check.log` | Runs at 15:16:01 and 15:18:03 without manual input |
| Set a production schedule | `crontab -e` → `*/30` | Runs every 30 minutes (`crontab.txt`) |

### How the script works

- `df`, `free` + `awk` and `/proc/loadavg` give disk, memory and CPU load.
- `systemctl is-active --quiet` inside an `if` detects a stopped service.
- `tee -a` prints each line and appends it to `~/health-check.log` with a timestamp.
- `exit $STATUS` returns 0 (healthy) or 1 (problem), so CI or monitoring tools can react.

### What I learned

- No spaces around `=` in Bash variables; use `${var}` when text follows it.
- `$?` holds the exit code of the last command.
- Cron's five fields are minute, hour, day of month, month and day of week; `*/2` means every 2 minutes.
- Test the failure path on purpose: a check is only useful if it catches a real problem.

### Files

| File | Purpose |
|---|---|
| `bash-basics.sh` | Practice: variables, if/else, loop, function |
| `health-check.sh` | Disk, memory, load and service checks with logging and exit codes |
| `crontab.txt` | Cron schedule used |
| `screenshots/` | Evidence 01–05 |

### Screenshots

| # | File | Shows |
|---|---|---|
| 01 | `01-bash-basics-output.png` | Bash basics output |
| 01b | `01b-bash-basics-script.png` | Creating the practice script |
| 02a | `02a-health-check-script.png` | Health-check script source |
| 02b | `02b-health-check-healthy.png` | Healthy run |
| 03 | `03-health-check-fail-nginx.png` | nginx stopped → FAIL, exit code 1 |
| 04a | `04a-crontab-installed.png` | Crontab installed (`crontab -l`) |
| 04b | `04b-crontab-nano.png` | Cron line in the crontab file |
| 05 | `05-cron-automatic-runs.png` | Two automatic runs, 2 minutes apart |
