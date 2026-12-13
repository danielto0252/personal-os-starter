---
name: setup-personal-os
description: Set up a personal OS - a git repo of markdown that holds everything about the owner (profile, goals, projects, health, family, pets, home, hobbies, finances, career, travel) plus weekly and quarterly review rituals - by interviewing the owner and filling it with real context. Resumable across sessions. Use when the owner asks to set up, start, continue or resume their personal OS, or to continue onboarding.
---

# Set up a personal OS

You are building a personal OS for the person you are talking to (**the owner**). The OS is a
folder of plain markdown under git that an AI agent reads to know the owner deeply and help
them in every part of life. **An OS with empty files is useless. The interview is the product.**
Scaffolding takes five minutes; filling takes a few sessions.

`STARTER` below means the folder that holds this skills collection: the parent of the
`skills/` folder that contains this file. `OS` means the folder the owner wants the OS in
(usually the current working directory; confirm it once).

## Before anything: resume or start?

- If `OS/_system/onboarding.md` exists, this is a **resume**. Read it, read the root
  `AGENTS.md`, say in one line where things stand ("Profile and goals are done; next is
  family"), and continue at the first step that is not `done` or `skipped`.
- Otherwise, if `OS` already has files other than `.git`, stop and ask whether to use a
  different, empty folder. Never overwrite the owner's files.
- Otherwise, start Phase A.

## How to interview (applies to every phase)

- **One question at a time.** Never send a list of questions.
- **Every question can be skipped.** "Skip" moves on immediately with no follow-up.
- **Brain dump first, then follow-ups.** Each area opens with an open invitation to talk.
  File what you heard, then ask only the core questions the dump did not answer.
- **Offer to import before asking.** Before an area, ask once: "Do you have anything I can
  read for this - a resume, a notes export, a vet record, a health summary?" Read it, derive
  facts, and ask only what is left. Never copy the document itself into the repo; keep a
  pointer to where it lives.
- **Write back immediately.** After each answer, write it to its file in the same turn and
  say in one line where it went: "Filed under life/pets/AGENTS.md - Medicines."
- **Use the owner's words** for values, visions and reasons. Tidy grammar; do not rewrite meaning.
- **Date anything that can go stale**: "as of YYYY-MM-DD".
- **Never store secrets**: passwords, account numbers, card numbers, ID or tax numbers, door
  codes. If the owner offers one, say you will record only where it is kept.
- **Other people's private details**: record what the owner needs, ask before recording
  anything sensitive about someone else.
- **Watch the energy.** If answers get short, offer to stop. Mark the area `partial` in
  `onboarding.md` with which core questions are left, commit, and tell the owner how to resume
  ("say: continue my OS setup").
- **Commit after each area**: `git add -A && git commit -m "onboarding: <area>"`.

## Phase A - scaffold

Ask these one at a time:
1. "What is your name, and what should I call you?"
2. "In one or two sentences, who are you and what is going on in your life right now?"
3. "Which of these areas do you want in your OS? career, finances, health, family, pets, home,
   hobbies, projects, travel. Add any I missed." (Offer: pets can be its own area or part of
   family.)
4. "Which apps do you already use for calendar, tasks or reminders, and notes?"
5. "When you have a thought on your phone, where should it go so I can pick it up later? Two
   options: a file called inbox.md in a synced folder (Google Drive, iCloud, Dropbox), or an
   email to yourself with a label I can read." Recommend the synced file if the owner's harness
   cannot read email.
6. "Once a year we move the year's logs out of the OS to keep it small. Where should they go: a
   folder in your notes app, a cloud drive folder, or an archives folder inside the OS?"
   Recommend `archives/<year>/` inside the OS if unsure.

Then build the OS from `STARTER/skills/setup-personal-os/templates/`, replacing every
`{{...}}` placeholder with real content or deleting the line:

| Template | Goes to |
|---|---|
| `AGENTS.md` | `OS/AGENTS.md` (module map: one row per named area, status `scaffolded`) |
| `CONTEXT.md` | `OS/CONTEXT.md` (one entry per area, with its edges) |
| `focus.md` | `OS/focus.md` (leave the placeholders until Phase B closes) |
| `decisions-log.md` | `OS/decisions/log.md` (first entry: "Set up this OS") |
| `connections.md` | `OS/connections.md` (rows from answers 4-6; drop rows that do not apply) |
| `profile-about-me.md`, `profile-values-goals.md`, `profile-principles.md` | `OS/profile/about-me.md`, `values-goals.md`, `principles.md` |
| `module-charter.md` | `OS/life/<area>/AGENTS.md`, one per named area |
| `GARDEN.md` | `OS/GARDEN.md` |
| `inbox.md` | `OS/inbox.md`, or at the synced path from answer 5 (record the path in `connections.md`). Skip if the owner chose email. |
| `onboarding.md` | `OS/_system/onboarding.md` |
| `adapter-gemini.md` | `OS/_system/adapters/gemini.md` (set today's date) |
| `gemini-settings.json` | `OS/.gemini/settings.json` |
| `antigravity-rule.md` | `OS/.agents/rules/os.md` |
| `gitignore` | `OS/.gitignore` |

Also:
- Copy `STARTER/skills/kata`, `garden`, `quarterly-review` and `sweep-inbox` into
  `OS/.agents/skills/`.
- Copy `STARTER/tools/os-search/` into `OS/tools/os-search/` and run
  `python3 OS/tools/os-search/os-search reindex` once. If `python3` is missing, tell the owner
  and remove house rule 12 from `AGENTS.md`.
- Fill `about-me.md` Basics from answers 1-2. Leave the rest of the profile for Phase B.
- Do **not** create empty folders (`archives/`, `tools/` other than os-search, `life/<area>/`
  subfolders). They appear when they get content.
- `git init` (if needed), `git add -A`, `git commit -m "Set up personal OS"`.
- Recommend a **private** remote and give the command, but do not create one.

Tell the owner: "The skeleton is ready. Now the important part: filling it. This takes a few
sessions; we can stop any time and pick up later."

## Phase B - fill

Work through the steps in `onboarding.md` in this order: **profile, goals**, then the owner's
areas in this order where present: **projects, family, pets, health, home, hobbies, finances,
career, travel**, then any custom areas.

For each step, open `STARTER/skills/setup-personal-os/questions/<area>.md` and follow it:
opening dump, file, core questions not yet answered, optional questions while the owner is
engaged. For a custom area with no question bank, use the same shape: an opening dump, then
5 core questions you write from the charter sections (purpose, what good looks like, standing
facts, a vision, how the OS should help).

After each area:
- Set the module's status in the root `AGENTS.md` to `active` if it now has real content.
- Fill the area's line in `CONTEXT.md` if it sharpened.
- Remove any charter section that is still only a placeholder.
- Update `onboarding.md` (`done`, `partial` with notes, or `skipped`) and commit.

**Close of Phase B:**
1. Write `focus.md` from the goals step (quarter, 1-3 items, maintained areas, not this
   quarter, how we will know).
2. Fill the "Who {{owner}} is" summary in the root `AGENTS.md` from the profile.
3. Show a one-screen summary: what the OS now knows, by area, in one line each, and the three
   biggest gaps (add them to `profile/about-me.md` "To learn over time").
4. Commit.

## Phase C - design the kata

Follow `STARTER/skills/setup-personal-os/kata-design.md`. It produces
`OS/_system/kata-template.md` and runs a first dry-run kata.

## Close of setup

1. Teach the loop in five lines:
   - "Say **sweep my inbox** at the start of a session when you have captured things."
   - "Run the **kata** every {{kata day}}."
   - "Run **quarterly-review** at the start of each quarter; in January use annual mode."
   - "Say **garden** whenever things feel messy."
   - "Just talk to me about your life; I will keep the OS up to date as we go."
2. Add a decision-log entry: "Onboarding complete", listing areas done and skipped.
3. Delete `_system/onboarding.md`. Skipped areas stay as gaps that the gap-question rule will
   return to over time.
4. Commit, and offer to push if a private remote exists.
