# TheGrowther - AI builds

Systems I build with AI agents for marketing and operations work. Each folder is one case: the problem, how the system works, the stack, the result, and what I would change.

I'm Piotr Wojciechowski: 15+ years in AdTech, programmatic and performance marketing. I now build with Claude Code, Codex and n8n.

## Cases

| Case | What it is | Type |
|---|---|---|
| [Second Brain Builder](second-brain-builder/) | A method for building a custom second brain on Claude Code or Codex: pre-interview, AI-run interview, build sessions | illustrative |
| [Ad Market Research](ad-market-research/) | Market-wide research of Meta ads: every brand in a market read creative by creative, compared with the same market abroad, turned into plays to test | illustrative |

## How this repo is built

This repo runs the same process I use for client work, in public:

- Every change is a branch and a pull request, reviewed by a second AI model (Codex) before merge.
- A local publish gate blocks any push that carries secrets, IDs or private names. CI runs the same checks again.
- Every case folder has an agent card (`AGENTS.md`, `CLAUDE.md`), so any coding agent can pick up the case in seconds.

The flow on one page: [docs/process.md](docs/process.md).
