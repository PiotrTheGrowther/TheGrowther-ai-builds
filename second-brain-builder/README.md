# Second Brain Builder

A framework for building a personal second brain on Claude Code or Codex: one folder of plain files that the AI reads at the start of every session, so it stops starting from zero.

Every second brain built with it is custom. The method that builds it is the same each time.

> It is not a prompt problem. It is a context problem. None of your tools knows anything about you, so each one starts from zero. When the context is good, the single prompt stops mattering.

## The method in 6 steps

| # | Step | Person's time | Builder's time | Output | File |
|---|---|---|---|---|---|
| 1 | Pre-interview call | 15-20 min | 15 min + notes | 15 answers, one clear "Monday morning" job | [`1-pre-interview.md`](1-pre-interview.md) |
| 2 | Write their interview file | - | 1-2 h | `interview.md` written for that one person | [`2-interview-template.md`](2-interview-template.md) |
| 3 | Self-run interview | 60-90 min, alone | 0 | Structure, rule file, knowledge, first routines, report | their `interview.md` |
| 4 | Review session | 60 min | 60 min | What to add and cut, structure locked | [`3-after-interview.md`](3-after-interview.md) |
| 5 | Build sessions | 60 min each | 60 min + prep | One routine or agent that works, per session | [`3-after-interview.md`](3-after-interview.md) |
| 6 | Check-in report | 20 min alone + 30 min call | 30 min | What is used, what to keep, next focus | [`3-after-interview.md`](3-after-interview.md) |

The builder's time goes into the interview file, not into long calls. The AI does the interviewing. This is the part that scales.

## What is fixed, what is custom

| Fixed in every build | Custom for every person |
|---|---|
| 6-9 main folders. The root is locked once confirmed | Folder names, language, which folders exist |
| Rules live in 1-2 files only | Rule file name: `CLAUDE.md` (Claude Code) or `AGENTS.md` (Codex) |
| The AI interviews, the person answers by voice or text | Which blocks run, in what order |
| Nothing is deleted. Every change is shown before it is saved | Known facts the AI confirms instead of asking |
| Every work output is a file the person can edit | Privacy level: names or initials, work only or personal too |
| One routine = one recipe file + one output folder | Which routines and agents get built |
| Voice notes are read only when asked | Tool and devices (Mac / Windows, iPhone / Android) |

## The build behind this framework

| | Build A |
|---|---|
| Who | Solo coach, own business next to a full-time job |
| Tool | Claude Code, Windows + Android |
| Start | A working setup already existed, so the interview scanned it first |
| Structure | 8 folders, rules in `CLAUDE.md` + `7-System/brain.md` |
| Language | English chat, Polish and English materials |
| Modules used | Voice, knowledge, sales process, content channel, voice notes |
| After the interview | Added their own pipelines in the first week. Workshop prep went from 4-8 h to about 1 h (the client's words, on video) |

Build A's lesson changed the method: version 1 of the interview assumed a blank start. One conversation showed the client already had a working setup, so version 2 scans first, keeps what works and never deletes. Every interview now asks about the starting point before anything else.

## Design rules (learned from real builds)

1. **Their words, not ours.** Quotes from the pre-interview go straight into the interview file as known facts.
2. **No job, no build.** If the person cannot say what they will ask on Monday morning, the structure dies within a week.
3. **Scan first, never delete.** Safe for anyone who already has something that works.
4. **Locked structure, rules in one or two files.** The person always knows where things go and where every rule lives.
5. **Show before save.** The person approves every file. A progress log lets them stop and resume.
6. **Explain every file in one sentence.** They should understand the system well enough to grow it alone.
7. **Live tests inside the interview.** A routine is run on real input before the interview ends, not described.
8. **The person owns everything.** The builder does the engineering. The person brings the knowledge.
9. **Simple beats heavy.** Drop a tool (Obsidian, a VPS, a bot) as soon as a simpler route works.
10. **Build agents from outputs, not prompts.** When replacing an existing tool, its past outputs are the benchmark. The person judges the output, never the prompt.
11. **Data rules first.** In a company, ask about names vs initials and the company's AI policy before any team data goes in.

## Credits

The interview approach builds on [super-brain](https://github.com/superhero-tech/super-brain) by AI Product Heroes (MIT licence), adapted for a self-run interview and for builds on top of an existing setup.
