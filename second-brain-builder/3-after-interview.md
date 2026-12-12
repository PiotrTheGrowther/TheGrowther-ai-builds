# Steps 4-6 - After the interview

The interview gives the person a structure and a first routine. These sessions turn it into something they use every week.

---

## Step 4 - Review session (60 min)

**Before the call:** read their `interview-report.md` and progress file. Prepare one page (or a short scroll page) with a numbered agenda, "where you are", exact steps and one test prompt per step.

| Min | Block | What happens |
|---|---|---|
| 0-10 | Where you are | They show the latest real output. "What did you run since the interview? What annoyed you?" |
| 10-30 | Add and cut | Go through the report: what feels unnecessary, what is missing, open questions. Cut first |
| 30-50 | Connect one thing | One connector or tool, tested on a real task. One at a time, never three |
| 50-60 | Lock and decide | Confirm the structure: from now on it changes only when they decide. Decisions for today in writing |

**Risks:**
- They have not used it since the interview → the session becomes "why not", then build the smallest routine, not the best one.
- The call turns into tool fixing → hard stop at 25 minutes of fixing. The rest goes to Open questions.

---

## Step 5a - Build a routine live (60 min)

**Goal:** one routine they run every day or every week leaves the call. Everything else is secondary.
**Setup:** they share their screen with the AI open in the second-brain folder. Ask before recording.

| Min | Block |
|---|---|
| 0-3 | Open: "One goal today: you leave with one routine that works." |
| 3-13 | Where you are: the AI reads the report and progress file, summarises in 5 points. Then: "Which task ate most of your time this week?" |
| 13-25 | Fix only what blocks the chosen routine |
| 25-30 | Pick the routine. Default: the Monday-morning task. Override: a bigger time-eater named in the last question |
| 30-52 | Build live (5 steps below) |
| 52-60 | Close: when it runs, homework, next date |

**Build live in 5 steps:**

1. **Real input.** The latest transcript, today's inbox, this week's data. Never a test case.
2. **"Good" list.** Ask: "How will you know the result is good?" 3-5 points. The AI writes them into the recipe under `## Done well`.
3. **Run 1.**
   > `Run the <name> routine. Read the recipe in <routines>/<name>.md and save the result in <outputs>/<name>/<today>.md.`
4. **They mark the gaps.** Every "this is wrong" or "this is missing" goes back into the recipe:
   > `Add this to the recipe in <routines>/<name>.md so it is right next time. Show me the change before saving.`
5. **Run 2** on the same input. They compare. Stop when they say "I would use this".

**Homework (2 things only):** run it on schedule; every manual fix goes back into the recipe with the prompt from step 4.

---

## Step 5b - Find the next routines (self-run, 20 min)

A file they run alone once the first routine works. The AI reads their routines, outputs, notes and (if visible) past conversations, finds tasks done 2-3 times or more, and proposes 3-8 recipes, most useful first. Each proposal:

```
RECIPE <n>
Name: short-lowercase-name
New or fix: new routine / fix of <existing>
Starts when: what triggers it
How often: daily / weekly / a few times a month
Takes today: roughly
Steps: 1. ... 2. ...
In: data it uses
Out: the finished result and where it lands
Done well: 2-3 points that tell a good result
Why: one sentence
END RECIPE
```

Proposals are saved to one file. They pick 1-2. Only then does the AI write recipes and create output folders. A **Decisions** section at the end of the proposals file records what was picked, saved, or left for later.

---

## Step 5c - Rebuild an agent from its outputs (when a tool is going away)

Use when the person depends on an agent or tool they will lose, and its prompts are not available.

1. **Harvest before access ends:** past outputs they liked, the questions the agent asked, anything it says about its structure (persona, voice, modules, knowledge, limits). Name and date each file.
2. **Benchmark:** the AI writes a "good result" list from the harvested outputs.
3. **Build in their second brain**, on their own knowledge pages, not as a 1:1 copy.
4. **Loop until the output meets every point** on the list. The person judges the output, never the prompt.
5. **Ship as a skill or routine** in their structure, with one test prompt.

---

## Step 6 - Check-in report (self-run, 15-20 min, then a 30-min call)

A one-off file the person runs alone. It tells the builder what works, and both of them where to spend the next two weeks. It is not a routine.

**Stage 1 - data first, no questions.** For each routine: rhythm from the recipe, number of results, date of the last one, days since, date of the last recipe change (a recipe change is not use). Status compared with its own rhythm:
- **works** - results appear roughly on rhythm,
- **uneven** - gaps, or the last result is older than 2 cycles,
- **stalled** - no results, or the last is older than 4 cycles,
- **too little data** - fewer than 3 results,
- **set up only** - recipe exists, no real results.

"Cannot tell" is always allowed. Setup files and test runs do not count as use.

**Stage 2 - short draft** (5-8 lines) shown to the person: what works, what stalled, what could not be measured.

**Stage 3 - up to 6 questions,** one at a time, each skippable:
1. "The data shows <works> and <stalled>. Is that right? Why did <stalled> stall?"
2. "What gave you the most? One concrete example."
3. "Roughly how much time does it save per week, and how much does it cost to run? Zero or negative is a fine answer."
4. "What annoys you or doesn't work?"
5. "What would you tell a colleague about how it was built?"
6. **Consent, always asked:** show answers 2-5 exactly as they will appear and ask: "May these be quoted publicly? Yes with your name / yes without / no. May the company be named?" No answer or an unclear one = no consent.

**Stage 4 - report,** every section tagged **[data]**, **[person]** or **[data + person]**: period and sources, routines table, observations (each with a number or date), what to keep, max 3 focus points for the next 2 weeks, what could be simplified (proposals only), their opinion, consent.

**Privacy, checked sentence by sentence before showing:** no names of people, no company numbers, KPIs, budgets, project names or team size, no content of mails, chats, transcripts or documents. Usage numbers (count of results, dates, gaps) are fine. Anything sensitive in an answer is replaced with a marker such as `[project name removed]`. The AI never sends the report: the person reads it and sends it.

---

## Testimonials

- Ask only after 2+ weeks of real use, through the consent question in Step 6.
- Quote only the exact words they approved. Name the company only with an explicit yes.
- Video: record their answers once; the builder can re-record their own questions separately.
