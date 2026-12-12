# How a change ships

One page. The rules agents follow are in [AGENTS.md](../AGENTS.md); this is the flow behind them.

## The flow

```
worktree + branch -> scripts/check.sh -> push (pre-push gate) -> draft PR (template)
  -> CI -> Codex review on the head SHA -> fixes -> new push = new review
  -> Piotr merges when CI is green on the reviewed head
```

## 1. Publish gate (local, before push)

Public repo = anything pushed is published: branches, PRs and CI logs included. So the real gate runs on the laptop, before the push.

- `scripts/hooks/pre-push` runs `scripts/check.sh` on every push. Install once per clone: `git config core.hooksPath scripts/hooks`.
- `check.sh` runs gitleaks over the full history and the working tree, the public-safety scan over every commit (lines, messages, author e-mails, file names, branch names), JSON validity and markdown links.
- It also matches a **private denylist** of names (clients, partners, people who did not agree to be named). The list lives only at `~/.config/tgl/denylist.txt` (or `$TGL_DENYLIST`). It never goes into the repo or CI.
- Fail-closed: no gitleaks or no denylist = push blocked. There is no skip flag. Never use `--no-verify`.
- Commits use the GitHub noreply address, so no personal e-mail is published.

## 2. Getting content in

- **Text and docs:** written for the public from the start. No client names, no numbers that identify a client.
- **n8n workflows:** `scripts/export-workflow.py private.json case/workflow.json`. It keeps an allowlist of fields, swaps credentials and IDs for `<PLACEHOLDERS>`, drops pinned data and owner info, and lists the nodes to read by hand (code, prompts, bodies).
- **PDFs and images:** opened and checked by hand. The scan cannot read them.
- **Case type:** `illustrative` = shows how it works with synthetic input and output, and states what is left out. `importable` = every sub-workflow included, setup steps in the case card.

## 3. Review

- Codex reviews read-only on the laptop (`/codex-review code`). No AI key in GitHub.
- The verdict goes into the PR as one comment: reviewed head SHA, verdict, found / fixed / rejected, a two-line summary for Piotr.
- A push after the review makes it stale. Run a fix check on the new head and post a new comment.

## 4. Merge

- Only Piotr merges. Before merging he checks: last Codex comment SHA = PR head SHA, CI green.
- `main` protection: pull request required, required check `ci`, branch up to date before merge, no force push, no deletion, rules apply to admins too.
- **Rebase and merge only.** Squash and merge commits are written by GitHub with the merger's account e-mail, which the gate blocks forever after. Same for the "Update branch" button: rebase locally and push instead.

## Agent cards

Every case folder has `AGENTS.md` (canonical) and `CLAUDE.md` (one line: `@AGENTS.md`), so Claude Code and Codex load the same card when they work in that folder. Card: purpose, files, how to run, inputs and outputs, invariants, type. 40 lines at most, no dates or status.
