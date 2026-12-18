# Week 3, Day 3 — GitHub Collaboration Workflow

**Intern:** Mubashir Fayyaz  
**Date:** 18 December 2026  
**Environment:** Zorin OS 18.1

I practised GitHub collaboration using my existing [Spoon-Knife fork](https://github.com/mubashir1255/Spoon-Knife).

| Task | Result |
| --- | --- |
| Clone, branch, commit and push | Cloned my fork, created `my-first-change`, committed eight README additions as `2449c88`, and pushed the branch to my fork. |
| Pull request and code review | Opened [Spoon-Knife PR #42808](https://github.com/octocat/Spoon-Knife/pull/42808) into `octocat:main`, reviewed the diff, and posted an [inline comment](https://github.com/octocat/Spoon-Knife/pull/42808#discussion_r4976440485) as the author. The PR remains open and unmerged. |
| GitHub Issues | Applied the `documentation` label to [issue #1](https://github.com/mubashir1255/Spoon-Knife/issues/1) and closed it as completed. |
| Branch protection | Activated [Protect main](https://github.com/mubashir1255/Spoon-Knife/rules/29898799) on my fork. It requires a pull request with zero required approvals and blocks branch deletion and force pushes. |
| SSH authentication | Ran `ssh -T git@github.com`. GitHub authenticated me as `mubashir1255` using my existing credentials. |

## Screenshot evidence

- [01. clone fork](screenshots/01-clone-fork.png)
- [02. feature branch](screenshots/02-feature-branch.png)
- [03. readme diff](screenshots/03-readme-diff.png)
- [04. readme commit](screenshots/04-readme-commit.png)
- [05. open pull request](screenshots/05-open-pull-request.png)
- [06. merge permissions](screenshots/06-merge-permissions.png)
- [07. files changed](screenshots/07-files-changed.png)
- [08. issue labeled](screenshots/08-issue-labeled.png)
- [09. issue closed](screenshots/09-issue-closed.png)
- [10. new branch ruleset](screenshots/10-new-branch-ruleset.png)
- [11. active ruleset](screenshots/11-active-ruleset.png)
- [12. ssh authentication](screenshots/12-ssh-authentication.png)

## What I learned

A fork is a GitHub copy linked to the upstream repository. A clone is my local working copy. A commit stays local until it is pushed, and a pull request proposes changes to its target branch.
