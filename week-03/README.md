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

---

## Day 2 — Git: commits, branches, merges and .gitignore

**Roadmap day:** Tuesday 1 Dec 2026 · **Completed:** 3 Dec 2026 · **Status:** Complete
**Machine:** Zorin OS laptop, Git 2.43.0 · practice repo `~/git-practice` + this repo

### Tasks completed

| Task | Command | Result |
|---|---|---|
| Configured Git | `git config --global user.name / user.email / init.defaultBranch main` | Default branch `main` |
| First commits | `git init`, `git add`, `git commit`, `git diff` | `a4b4df6 Add README`, `8c56f61 Describe the purpose of the repo` |
| Branch and merge | `git switch -c feature/add-notes`, `git merge` | Fast-forward to `977d8e1` |
| Merge conflict | Same line changed on `main` and `feature/title-a` | `CONFLICT (content)`, resolved in merge commit `9ee66af` |
| .gitignore | `*.env`, `*.log`, `*.pcap`, `*.pcapng` | `git add .` left secrets and logs untracked; `git check-ignore -v` confirms |
| Real repo feature branch | `feature/health-check-uptime` | `4f46795` .gitignore, `d967717` uptime check |
| Merge and push | `git merge`, `git push`, `git branch -d` | `d001bf5..d967717` pushed |
| Tested on Ubuntu | `scp` + `ssh ubuntu '~/week-03/health-check.sh'` | `INFO Uptime: up 1 hour, 6 minutes`; system healthy |

### What I learned

- Working folder → `git add` → staging → `git commit` → history.
- Branches keep work off `main` until ready; a fast-forward merge just moves `main` forward.
- Conflicts: keep the right text, delete the `<<<<<<<` / `=======` / `>>>>>>>` markers, then add and commit.
- `.gitignore` only blocks new files; a committed secret stays in history and must be changed.
- Run `git status` before `git add .` — it caught a stray file (`cript"`) from a broken paste.

Screenshots: `screenshots/day2/01` to `15`, in lab order.

## Day 5 — Python for Ops and Security

[Lab files, commands and evidence](day-05/README.md)

## Day 6 — Failed SSH Login Analyzer

[Mini-project, CLI tests and review evidence](day-06/README.md)
