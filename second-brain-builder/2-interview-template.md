# Step 2 - Writing the interview file

This file is read by the AI that writes someone's `interview.md` (and by the builder who checks it). The result is one file the person drops into an empty or existing folder, then types:

> `Read interview.md and walk me through the interview.`

The AI in their tool then runs the interview and builds the second brain while they answer.

---

## Part A - Five decisions before writing

Take them from the pre-interview notes. If one is unclear, ask the builder. Never guess.

| Decision | Options | What changes in the file |
|---|---|---|
| **Tool** | Claude Code / Codex | Rule file is `CLAUDE.md` or `AGENTS.md`. Command wording ("Claude", "Codex") |
| **Start** | Blank folder / existing setup | Blank: Block 0 = Start. Existing: Block 0 = Scan, Block 1 maps the old structure onto the new one, with backups |
| **Profile** | Operator (own business, clients, content) / Manager (team, meetings, reports) / mixed | Structure pattern (Part D) and modules (Part C) |
| **Language** | Chat language, materials language, publishing language | The whole file is written in the chat language. Language rules go into the rule file |
| **Privacy** | Work only or personal too / names or initials / Git or no Git | Data rules in "Instructions for the AI" and in the rule file |

Keep the interview to 60-90 minutes: the core blocks plus 2-4 modules. Pick the modules that serve the answer to "Monday morning" first.

---

## Part B - Skeleton of the interview file

Write the sections below in this order. Text in `<angle brackets>` is filled in for the person.

### 1. How to use (for the person)

- Where to put the file, which app to open, the exact sentence to type.
- Setup steps they do alone first (e.g. create a vault, connect a folder). 5 minutes at most.
- Time: about 60-90 minutes, can be split. The exact sentence to continue after a break.
- One line: nothing is deleted or overwritten, every change is shown first.

### 2. Instructions for the AI

- **Goal:** "You are interviewing <name> to build their second brain: a structure of folders and files that you read and that <name> views in <Obsidian / Finder>."
- **Who <name> is - known facts, confirm in one sentence, never ask again:** 6-10 bullets from the pre-interview, in their words. Include how technical they are. If they are not technical: "Speak plainly. Never use words like markdown, frontmatter or repo."
- **How to run the interview:**
  1. At the start, check for `<progress file>`. If it exists, this is a resumed session: read it and continue from the next block.
  2. One block at a time. Wait for the answer.
  3. They answer by typing or by voice. Answers can be long and messy: extract the content yourself, never ask them to repeat.
  4. Check first, ask second: before each block, look at what their files already say on the topic. Ask only for what is missing.
  5. Follow up once on a generic answer ("everyone", "better results"). Then move on.
  6. "I don't know" or "skip" is fine: write it under `## Open questions` in the relevant file.
  7. Show every file before saving. Save only after "ok" / "save".
  8. After each saved block, append one line to `<progress file>` (block number + date).
  9. For every file you create, say in one sentence what it is for and who reads it.
- **Never break what works** (required for an existing setup, harmless for a blank one):
  - Never delete anything. Never send a message or e-mail.
  - Never overwrite, move or rename an existing file or folder without their OK. Ask group by group.
  - Before changing an existing file, copy the original to `<backup folder>`, keeping its path.
  - Before moving a file, check whether a skill, command or other file refers to its path. If yes, tell them, then update the reference with their OK or leave the file where it is.
  - If a working process already does something, do not build a second one next to it. Describe it and link to it.

### 3. Blocks

Core blocks in this order, modules in between. Every block names the file it writes to.

### 4. Structure

The tree from Part D, one comment per folder.

### 5. Rule file templates

From Part E, filled in with what is already known. Everything not known yet says "Not set yet (Block N)".

---

## Part C - Block library

### Core blocks (every build)

**Block 0 - Start or Scan (5-10 min)**
- Say hello. In 3 sentences: how many blocks, nothing is saved without OK, what they have at the end.
- **Blank start:** check the folder is empty. If not, show what is there and ask what to do with it.
- **Existing setup:** scan without changing anything: folder tree 2 levels deep, the rule file, any files about them or their processes, their skills and commands (one line each). Show a 3-part summary: your folders, what the AI already knows about you, your processes. Ask: what works and must stay exactly as it is? What don't you use? What is missing? Save to `<outputs>/interview-scan.md`.
- State the main rule before creating anything: "Everything I create goes into one of the folders, never loose in the main folder. You can drop files anywhere. I won't move or change them without your OK."

**Block 1 - Structure and rule file (10 min)**
- Show the target structure, one sentence per folder.
- Existing setup: show a mapping table for everything from the scan ("moves to ...", "stays where it is", "tool folder, stays", "leave aside for now"). Prefer "stays where it is" for anything a working process depends on. OK group by group.
- After OK: create the folders, write the rule file(s) from Part E. Existing rule file: back it up, then merge the rules they want to keep.
- Say: "This is now the only place where the rules of your second brain live."
- Give a short list of materials to drop into the inbox folder. Whatever is missing becomes a task.

**Block 2 - Context and goal (10 min) → `about.md`**
1. How would you describe what you do to a friend over coffee?
2. Who are your clients or stakeholders? Describe the last 2-3 situations: who, what they came with, what changed.
3. What do you offer or own today?
4. How many hours a week do you realistically have for this?
5. Your goal for the next 6-12 months, in your own words. How will you know you got there?

**Block 3 - How AI should work with you (10 min) → `about.md`**
- Step 1, test results: ask them to paste or drop Gallup, Insights Discovery, FRIS or DISC results. Extract only what changes how to work with them (strengths, blind spots, communication style, decision style) as 5-8 bullets. Never copy the report. Ask: "Does this sound like you? What is off?"
- Step 2, ask only what the tests did not answer:
  - Directness: A) blunt · B) direct but respectful · C) diplomatic
  - Format: A) bullets · B) prose · C) depends
  - Length: A) short, bottom line first · B) a paragraph of context and the answer · C) full reasoning
  - Push: A) hard · B) balanced · C) supportive
  - When does AI frustrate you most? One concrete example.
- Add the known facts from the pre-interview as confirmed.

**Block N-1 - Voice notes and live test (5 min) → voice notes folder**
- Explain: voice notes are read only on request, newest first, never changed or moved.
- Ask: what do you record with? Suggest file names `YYYY-MM-DD-short-topic`.
- Set up the phone route if it is simple (e.g. Obsidian on the phone pointed at the voice-notes folder). If not, write it under Open questions.
- **Live test:** they dictate 1-2 minutes, save it, then ask e.g. "Read my latest voice note and help me with the problem I described." Do only what they ask. Output goes to the outputs folder, never into the note.

**Block N - Wrap-up (5 min) → `<outputs>/interview-report.md`**
1. Update the map in the rule file with everything that was created.
2. Show the structure as a tree, one sentence per file.
3. Test drive: run the Monday-morning task from the pre-interview on real input.
4. Save the report for the review session:
   - what existed before, what stayed, what moved, what was added,
   - which live tests worked and which did not,
   - all open questions in one place,
   - what feels unnecessary,
   - 3 things they want to discuss.

### Modules (pick 2-4)

**Voice → `voice.md` (examples) + rule file "Writing" section (rules)**
1. Paste or dictate 3 texts you wrote and are happy with.
2. Words and phrases you use often.
3. What would you never write? What instantly screams "AI wrote this"? (start the list with a few typical AI phrases in their language)
4. Formal or informal address? Emoji? Short or long sentences?
5. Whose style do you like (1-2 people) and why?

Rules (answers 2-4) go to the rule file. Examples (answer 1 + a short description of their style) go to `voice.md`, with no rules in it. One section per language if they write in two.

**Knowledge → knowledge folder, one page per concept**
1. Walk me through your framework or method: parts, order, what each part is for.
2. What other methods, exercises and tools do you use?
3. 2-3 client or project stories, no names: starting point, what you did, result.
4. Your own story: why do you do this?

Each page has a short header (title, type: concept or case, language, sources, status: draft or reviewed). Keep an `index.md` and a `log.md`.

**Process (sales, delivery or any repeated process) → `<projects>/<process>/process.md`**
1. Walk me step by step from the first trigger to the finished result. What happens at each stage, with which tool?
2. What must the analysis of each stage pull out?
3. What feedback on your own work is most valuable?
4. What does the final output look like, part by part?
5. If a tool or agent does part of this today: what makes its output good? (if examples were dropped in, offer to read them now)

If a skill or command already does part of it, keep it and describe it in `process.md`. Do not build a second one.

**Content channel → `<projects>/<channel>/`**
1. Who do you write for? One specific person.
2. What should they think or do after reading?
3. What have you published so far, and what worked best?
4. What stays constant in visuals?
5. Publishing language?

Write `brief.md` (with Open questions), an empty `content-ideas.md` and a `drafts/` folder.

**Team cards → `<team>/`, one file per person**
- Ask first: "These cards are read by an external AI model. Names or initials?" Remind them it is their decision and their company's policy.
- Per person: role, current work, development goal, agreements, 1:1 history. Start with the 3-5 most important people; the rest becomes a task.
- Recurring meetings: which ones, how often, which are recorded, where the transcripts are.
- **Live test:** ask the meeting connector for the latest transcript. Works: no meetings folder needed, write that into the map. Does not work: ask whether they can download transcripts as files, then create a meetings folder.

**Routines → `<routines>/` (recipes) + `<outputs>/<routine>/` (results)**
- Explain the rule: one routine = one recipe file + one output folder with the same name. Results are saved as `YYYY-MM-DD.md`. A recipe says when the routine runs, where its data comes from, what the result looks like, and how to tell a good result.
- Start with the Monday-morning task. Then the 1-3 most important recurring meetings or reports.
- **Live test:** run the routine on today's real data, save the result, ask "What should change?", update the recipe.

**Manager mirror → `<me>/mirror.md` + `<routines>/meeting-analysis.md`**
1. What kind of manager do you want to be? 3-5 concrete promises to yourself.
2. After analysing your meeting, what should I tell you, and how hard?

The recipe: take a transcript, compare it with the promises, list 3 things done well and 3 to improve, with quotes. **Live test** on one real meeting if transcripts work.

---

## Part D - Structure patterns

Pick one, rename folders into the person's language, drop folders they will not use. Stay within 6-9 main folders. Folders that depend on a live test (e.g. meetings) are created only when needed.

**Operator** (own business, clients, content) - 8 folders

```
CLAUDE.md                 hard rules + map, read first every session
1-Daily/                  voice notes and personal notes, read only on request
2-Inbox/                  materials to process
3-Clients/                one folder per client, everything about the client in one place
4-Projects/               own projects: index.md, process folders, content channel
5-Knowledge/              one page per concept + index.md + log.md
6-Raw/                    originals after processing + pre-interview backup
7-System/                 brain.md (all other rules), about.md, voice.md, templates/, skills/
8-Outputs/                AI reports, analyses, interview progress and report
```

**Manager** (team, meetings, reports) - 6 folders

```
AGENTS.md                 rules + map, read first every session
1-Notes/
  voice/                  dictated notes, read only on request
  documents/              reports and files dropped in by hand
2-Meetings/               ONLY if transcripts cannot be read through a connector
3-Team/                   one card per person
4-Routines/               one recipe per routine
5-Me/                     about-me.md (context, goals, test results, how to work with me), mirror.md
6-Outputs/                one subfolder per routine + other/ for one-off results, progress, report
```

---

## Part E - Rule file templates

### One rule file (Manager pattern, or anyone who wants it simple)

```markdown
# Second brain - <name>

At the start of every conversation, read `<about file>`.

## Rules
1. Every file you create goes into one of the folders, never into the main folder. Not sure where? Ask me. I can drop files anywhere, also into the main folder. You may read them, but never move or change them without my OK.
2. We talk in <language>. Materials can be in <languages>. Do not translate them.
3. Routines: when I ask for a routine, read its recipe in `<routines>/` and save the result in `<outputs>/<routine>/YYYY-MM-DD.md`. New routine = new recipe + new output folder with the same name. One-off results go to `<outputs>/other/`.
4. Voice notes are read only when I ask, newest first. Never change or move them.
5. Never delete anything. Before changing one of my files, show the change and wait for OK.
6. Never send e-mails or messages without my explicit OK.
7. Never invent facts about me or the people I work with. If you don't know, ask.
8. Work output = a file. Short answers stay in the conversation.

## Map
| What you are looking for | Where |
|---|---|
| ... | ... |
```

### Two rule files (Operator pattern, for people who will grow the system themselves)

`CLAUDE.md` holds the hard rules and the map. Keep it short:

```markdown
# Second brain - <name>

Read at the start of every session: `7-System/brain.md` and `7-System/about.md`. Before writing anything in my name, also read `7-System/voice.md`.

Hard rules:
1. The main structure is locked: never create a new folder or file in the root. Everything new goes inside one of the main folders. If something does not fit, ask me.
2. Talk to me in <language>. My materials can be in <languages>.
3. Work output (drafts, analyses, proposals) = a file I can edit. Questions and short answers stay in chat.
4. The voice-notes folder is read only when I ask. Never move, sort or edit it.
[+ hard rules kept from the previous rule file]

All other rules: `7-System/brain.md`.

Map: [table: topic → file]
```

`7-System/brain.md` holds everything else, with one section each:

- **Architecture:** table of folder / what lives here / who writes (person, AI or both).
- **Locked structure:** root = rule file + main folders + items the person kept where they were. New folders and files only inside a main folder. Never rename, merge or delete a main folder. Hidden tool folders stay where the tools put them. The structure changes only when the person decides.
- **Language:** chat, materials (never ask to translate), publishing. A page is written in the language of its source. Quotes are never translated.
- **Writing:** phrases to use, banned phrases, address, emoji, sentence length, per language. Examples live in `voice.md`.
- **Voice notes:** one file per note, read only on request, newest first, no sorting.
- **Processing the inbox:** only when asked. Read the whole thing, show what you will create or update, save after OK, log it. Then move the original where it belongs (client folder, project folder, or raw).
- **Knowledge pages:** one page per concept, links both ways, `index.md` updated, short header.
- **Limits:** never invent facts. A page with one source is one opinion. `status: reviewed` means the person read it, not that the AI is sure.
