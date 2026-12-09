---
name: gated-git-ship
description: Ship Nexus Ops changes through explicit path staging, quality gates, secret inspection, and interactively approved commits and pushes. Use only when the user explicitly requests Git shipping.
---

# Gated Git Ship

1. Confirm the requested scope and branch with `git status -s`. Check that
   `git check-ignore -- .env` succeeds. Stage explicit paths only, keeping
   other work intact. Verify the index contains only intended paths and inspect
   the staged diff for secrets without printing suspected values.
2. Run the four quality commands in `AGENTS.md`. Require every test to pass for
   feature work. Allow only known exercise failures for the initial
   `chore(lab): ...` scaffold or an explicit learner-requested `wip(...)`
   checkpoint on a non-main branch. Keep lint, format, typing, and test
   collection gates active for both exceptions. Leave failing learner code intact.
3. Show `git diff --cached --stat`. Obtain interactive approval under
   `approval_policy = "on-request"`, then create one atomic Conventional Commit.
4. Verify the remote and its target with `git remote -v`, redacting any
   credential in output. Obtain interactive approval before running
   `git push -u origin <branch>` under the same policy. Report the resulting
   commit and push status. On a remote failure, preserve the local commit and
   report the redacted error.
