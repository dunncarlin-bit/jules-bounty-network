# Quality Gates

Before any PR leaves the VM, all of these pass. The `quality-check.yml` workflow enforces them.

## Gate 1: Tests

- New tests added covering the change.
- For bug fixes: a regression test that fails on the pre-fix code (Jules verifies by checking out parent commit, running the new test, expecting failure).
- Full repo test suite passes locally in the Jules VM.
- No `xfail`, `skip`, `pending`, or commented-out tests added in this PR.

## Gate 2: Lint + format

- Repo-defined linter (eslint, ruff, golangci-lint, clippy, etc.) passes with zero new warnings.
- Repo-defined formatter (prettier, black, gofmt, rustfmt) leaves the diff clean.
- If repo has no linter, Jules picks the language default and runs it; doesn't add config to the repo.

## Gate 3: Transparency

- PR body contains the disclosure string (see `AGENT.md` Rule 1).
- Commit trailer `Co-Authored-By: Google Jules <jules@google.com>` present on every commit.
- Linked bounty/issue URL in PR body.

## Gate 4: Scope

- Diff touches only files necessary for the issue.
- No drive-by formatting changes outside the touched scope.
- No new dependencies unless the issue requires them; if added, justification in PR body + the maintainer's pre-approval reference.

## Gate 5: Similarity / IP

- `engine/similarity.py` runs. Threshold: any block ≥ 30 lines matching public training-data exemplars > 70% similarity → flag for human review before submit.
- License headers preserved in modified files.

## Gate 6: Security

- Static-analysis scanner (semgrep with default ruleset) runs on the diff. Any HIGH or CRITICAL finding blocks submission.
- No new env vars, secrets, or credentials introduced into source files.
- No `eval`, `exec`, `Function()` constructors, or dynamic SQL added unless the issue specifically required it.

## Gate 7: Acceptance criteria checklist

- PR body includes the issue's acceptance criteria as a checklist.
- Each item checked or explicitly noted as "deferred — see follow-up issue #X."

## Failure mode

If any gate fails, Jules:
1. Fixes the gate failure if possible (e.g., add the missing test).
2. If unfixable in this VM session, marks the bounty as `quality-gate-fail` in `data/rejected.csv`, writes the reason, releases the claim on the platform, exits.

Failed gate is not a free retry. Each gate failure increments the repo's `failed_attempts` counter; if `failed_attempts / total_claims > 0.4` over a 14-day window, the daily-hunt cron pauses and waits for human review.
