# Second Brain Builder - agent card

Type: **illustrative** (a method with templates; nothing here runs on its own).

## Purpose

A repeatable method for building a custom second brain on Claude Code or Codex: pre-interview, an interview file written for one person, a self-run AI interview, a review, build sessions, a check-in report.

## Files

| File | Use it to |
|---|---|
| `README.md` | Understand the method, the fixed vs custom parts, the design rules |
| `1-pre-interview.md` | Run the 15-question call and generate the interview file |
| `2-interview-template.md` | Make the 5 decisions, then assemble the interview file from core blocks and modules |
| `3-after-interview.md` | Run the review, build sessions, agent rebuilds and the check-in report |

## How to run

1. Fill `1-pre-interview.md` with the person's answers. Stop if there is no "Monday morning" job (Q7) or, in a company, no answer on AI policy (Q14).
2. Use its closing prompt with `2-interview-template.md` to write `interview.md` for that person.
3. The person runs `interview.md` alone in their own Claude Code or Codex folder.
4. Follow `3-after-interview.md` for every session after that.

## Inputs and outputs

- In: pre-interview answers (the person's own words).
- Out: one `interview.md` per person; after the interview, their folder structure, rule file(s), knowledge files and first routines, in their own setup.

## Invariants

- No real person, client or employer appears in these files. Only Build A is described, without names; other builds are not described at all.
- Quotes and results of a build appear only with that person's written OK.
- Keep the templates tool-neutral: every step must work in both Claude Code and Codex.
