## Why

<!-- The problem and the decision, in 1-3 lines. -->

## What changed

- `path`: what changes

## How it was checked

- [ ] `scripts/check.sh` green locally (pre-push hook ran)
- [ ] CI green on the head below

## Review

- Reviewed head SHA: `<sha>`
- Codex verdict: <!-- approve / revise; found X / fixed X / rejected Y -->
- Any push after the review = new review on the new head.

## Public-safe checklist

- [ ] No client, employer or partner names; no people named without their OK
- [ ] No e-mails, IPs, tokens, webhook URLs, IDs, real data rows
- [ ] n8n JSON only via `scripts/export-workflow.py`; flagged nodes read by hand
- [ ] Every PDF and image opened and checked by hand
- [ ] Case `AGENTS.md` states `illustrative` or `importable`
