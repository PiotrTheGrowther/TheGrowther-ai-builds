# TheGrowther-ai-builds - agent guide

Read this first. Claude Code loads it through `CLAUDE.md`; Codex reads it directly.

## What this repo is

A public portfolio of systems Piotr Wojciechowski built with AI agents (Claude Code, Codex, n8n) for marketing and operations work. Each top-level folder except `scripts/`, `docs/` and `.github/` is one case.

**Everything here is public:** every file, commit message, branch, PR, comment and CI log, from the moment it is pushed.

## Map

| Path | What |
|---|---|
| `<case>/README.md` | The case for humans: problem, how it works, stack, result, limits |
| `<case>/AGENTS.md` | Agent card for the case. Read it before touching the case |
| `<case>/CLAUDE.md` | `@AGENTS.md` |
| `scripts/check.sh` | Every check, one command. CI runs the same script |
| `scripts/public-scan.py` | Public-safety rules (CI-safe: never prints matched values) |
| `scripts/export-workflow.py` | The only way an n8n workflow enters this repo |
| `scripts/hooks/pre-push` | Runs `check.sh` before every push |
| `docs/process.md` | How a change ships: branch, PR, review, merge |
| `.github/` | PR template, CI |

## Invariants

1. Public by default. Never commit client or employer names, names of people who did not agree to it, e-mail addresses, IPs, tokens, webhook URLs, n8n credential, database or sheet IDs, or real data rows.
2. n8n workflows enter only through `scripts/export-workflow.py`. Never copy a raw export.
3. PDFs and images are opened and checked by hand before the first push.
4. Every change goes through a branch and a PR. Nothing is pushed to `main` directly.
5. Never bypass the pre-push hook (`--no-verify`). If `check.sh` fails, fix the cause.
6. Only Piotr merges, by pushing the reviewed PR head to `main` (`docs/process.md`). Never the GitHub Merge button.
7. Every case states its type in its `AGENTS.md`: `illustrative` (shows how it works, does not run as-is) or `importable` (runs after the listed setup).
8. English. No em dashes; use "-".

## Session start

1. Once per clone: `git config core.hooksPath scripts/hooks`.
2. Read this file, then the `AGENTS.md` of the case you work on.
3. One task = one worktree + one branch + one PR.
4. Before push: `scripts/check.sh`. It needs `gitleaks` and the private denylist (see `docs/process.md`).

## Where the truth lives

| Question | Source |
|---|---|
| How changes ship, who reviews, who merges | `docs/process.md` |
| What counts as unsafe to publish | `scripts/public-scan.py` + the private denylist |
| How a case works and runs | `<case>/AGENTS.md` |
| Why something changed | the merged PR |
