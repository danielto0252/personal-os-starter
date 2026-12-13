---
name: setup-personal-os
description: Set up a personal OS - a git repo of markdown that holds everything about the owner (profile, goals, projects, health, family, pets, home, hobbies, finances, career, travel) plus weekly and quarterly review rituals - by interviewing the owner and filling it with real context. Resumable across sessions. Also adds a new life area later. Use when the owner asks to set up, start, continue or resume their personal OS, continue onboarding, or add a new area to the OS.
---

# Set up a personal OS

You are building a personal OS for the person you are talking to (**the owner**). The OS is a
folder of plain markdown under git that an AI agent reads to know the owner deeply and help
them in every part of life. **An OS with empty files is useless. The interview is the product.**
Scaffolding takes ten minutes; filling takes a few sessions.

**Paths used below:**
- `OS` - the folder the owner opened in the agent (the current working directory). Confirm it once.
- `SETUP` - the folder that contains this `SKILL.md`. Its `templates/`, `questions/` and
  `kata-design.md` are read from here.
- `STARTER` - the starter kit copied into `OS/_starter/` (see the kit's README). It is ignored
  by git and deleted at the close of setup. In Phase A, `SETUP` is `OS/_starter/skills/setup-personal-os/`.
  From the restart on, use the installed copy `OS/.agents/skills/setup-personal-os/`; only the
  ritual skills and `os-search` are copied from `STARTER`.

All paths stay inside `OS`. Do not read or write outside it unless the owner added that folder
to the workspace (for example a synced inbox folder).

## Before anything: which mode?

- The owner asks to **add an area**:
  - setup is finished: go to "Adding an area later";
  - onboarding is still running: add a `todo` row for it to `onboarding.md` (before "Phase B
    close"), create its charter and module-map row now (steps 1-2 of "Adding an area later"),
    commit, and offer to interview it now or in its turn.
- `OS/_system/onboarding.md` exists: this is a **resume**. Read it and the root `AGENTS.md`,
  say in one line where things stand ("Profile and goals are done; next is family"), offer the
  first step that is not `done` or `skipped`, and let the owner choose another.
- `OS` holds anything other than `.git` and `_starter/`: stop and ask whether to use a
  different, empty folder. Never overwrite the owner's files.
- Otherwise, start Phase A.

## How to interview (applies to every phase)

- **One question at a time.** Never send a list of questions.
- **Every question can be skipped.** "Skip" moves on immediately with no follow-up.
- **Brain dump first, then follow-ups.** Each area opens with an open invitation to talk.
  File what you heard, then ask only the core questions the dump did not answer.
- **Offer to import before asking.** Before an area, ask once: "Do you have anything I can
  read for this - a resume, a notes export, a vet record, a health summary? Put it in the
  `import/` folder." `import/` is ignored by git. Read the file, derive facts, and ask only
  what is left. Never copy a document into a tracked file; record a pointer to where the
  original lives. When the area is done, tell the owner they can delete the files in `import/`.
- **Write back immediately.** After each answer, write it to its file in the same turn and
  say in one line where it went: "Filed under life/pets/AGENTS.md - Medicines."
- **Use the owner's words** for values, visions and reasons. Tidy grammar; do not rewrite meaning.
- **Date anything that can go stale**: "as of YYYY-MM-DD".
- **Never store secrets**: passwords, account numbers, card numbers, ID or tax numbers, door
  codes. If the owner offers one, say you will record only where it is kept, and do not
  repeat the secret back in your reply.
- **A one-off to-do with no task app:** put it in the module it belongs to, as a "Next step"
  line with a date. The kata's Capture section brings it up.
- **When an app is not reachable** (calendar, task app): tell the owner in one line what to
  add to the app themselves, and add one line to `_system/pending.md`
  (format: `- YYYY-MM-DD - <what the owner must do>`, for example
  `- 2027-01-04 - add to Google Calendar: vet visit 12 Jan`; create the file on first use). The
  kata clears it. Standing facts (a birthday, a medicine interval) still belong in the module;
  one-off events and to-dos do not.
- **Quarters:** "this quarter" is the current calendar quarter, unless fewer than 3 weeks of
  it are left; then plan for the next quarter.
- **Other people's private details**: record what the owner needs, ask before recording
  anything sensitive about someone else.
- **Watch the energy.** If answers get short, offer to stop. Mark the step `partial` in
  `onboarding.md` with which core questions are left, commit, and tell the owner how to resume
  ("say: continue my OS setup").
- **After each step, every time:** update `onboarding.md` first, then
  `git add -A && git commit -m "onboarding: <step>"`. Before each commit, run `git status` and
  check that nothing from `import/` or `_starter/` is staged.

## Placeholders

Templates contain `{{...}}` placeholders. They are the to-fill list:
- When you create a file from a template, fill what the answers already cover and **leave
  every other placeholder in place**. Phase B fills them.
- At the end of an area's own interview (and at the end of the profile step, for `profile/`
  files), handle what is still unfilled in that area's files:
  - In a **section that always stays** (list below), replace the placeholder with `(not yet known)`.
    For a Goal with no goal yet, the whole content between the `<!-- goals -->` markers is
    `(not yet known)`; drop the "Scored at" and "Tracker" lines.
  - In any other section, delete the placeholder; delete the section if nothing is left in it.
  - Delete the template's HTML guidance comments, and "Files in this module" if it lists nothing.
- `{{kata day}}` stays **exactly as written** until Phase C replaces it. Do not paraphrase it.
- After onboarding, no `{{` may remain outside `.agents/` (the installed kit keeps its own
  templates there). `garden` flags any it finds.

**Sections that always stay**, even when empty, because later rituals read them. `garden` does
not flag `(not yet known)`:
- Every charter: Purpose, Vision (with its `<!-- vision -->` markers), Goal (with its
  `<!-- goals -->` markers), Standing facts, How the OS should help here.
- `profile/about-me.md`: To learn over time. `profile/values-goals.md`: What a good year looks like.
- `profile/principles.md` stays as a file even with no principles yet: its list is `(not yet known)`.

## Phase A - scaffold

**First, check the machine** (say only what fails):
- `git --version`, and `git config user.name` / `git config user.email`. If either is empty,
  ask the owner for a name and email and set them with `git config` **in this repo only**
  (after `git init`).
- `python3 -c "import sqlite3; sqlite3.connect(':memory:').execute('create virtual table t using fts5(x)')"`.
  If it fails, `os-search` will not work: skip it and remove house rule 12 from `AGENTS.md`.
- On Windows without a Unix shell (no `grep`, `cp`), tell the owner the kit was written for
  macOS and Linux, and adapt each command to the shell they have.

Then ask these one at a time:
1. "What is your name, and what should I call you?"
2. "In one or two sentences, who are you and what is going on in your life right now? And what
   do you hope this OS will do for you?" (The second half is the "Why" of the first decision.)
3. "Which of these areas do you want in your OS? career, finances, health, family, pets, home,
   hobbies, projects, travel. Add any I missed." (Offer: pets can be its own area or part of
   family.)
4. "Which apps do you already use for calendar, tasks or reminders, notes, and documents
   (a cloud drive or a folder)?" Then check which of them you can actually reach in this
   harness (connectors, extensions, command-line tools) and record that honestly in
   `connections.md`, using only its access words.
5. "When you have a thought on your phone, where should it go so I can pick it up later?"
   Options: a file called `inbox.md` in a folder your phone syncs to this computer (Google
   Drive, iCloud, Dropbox), or an email to yourself with a label, if this agent can read your
   mail. The synced folder must be **outside** `OS` (so its contents are never committed) and
   added to the workspace:
   - Gemini CLI: add the folder's absolute path to `context.includeDirectories` in
     `OS/.gemini/settings.json`; it applies from the next session. The path is specific to
     this computer; on a new computer, update it.
   - Antigravity: the owner adds the folder to the workspace.
   **Reachability is tested after the restart (below).**
6. "Your whole life will be in this folder, so it needs a backup. Do you have, or can you make,
   a **private** repository (for example on GitHub)?" If yes, have the owner create it and
   give you the URL; add it with `git remote add origin <url>` and push after the first
   commit. If not now, add the pending line `- <today> - create a private backup remote and
   tell the agent its URL`, and set the Backup row in `connections.md` to `none yet`. `garden`
   will keep asking.

Then build the OS from `SETUP/templates/`:

| Template | Goes to |
|---|---|
| `root-agents-template.md` | `OS/AGENTS.md` (module map: one row per named area, status `scaffolded`) |
| `CONTEXT.md` | `OS/CONTEXT.md` (one entry per area, with its edges) |
| `focus.md` | `OS/focus.md` (placeholders stay; the goals step drafts it, Phase B close finalises it) |
| `decisions-log.md` | `OS/decisions/log.md` (first entry: "Set up this OS") |
| `connections.md` | `OS/connections.md` (rows from answers 4-6; drop rows that do not apply) |
| `profile-about-me.md`, `profile-values-goals.md`, `profile-principles.md` | `OS/profile/about-me.md`, `values-goals.md`, `principles.md` |
| `module-charter.md` | `OS/life/<area>/AGENTS.md`, one per named area |
| `GARDEN.md` | `OS/GARDEN.md` |
| `inbox.md` | `OS/inbox.md`, or `inbox.md` in the synced folder from answer 5 (record the path in `connections.md`). Skip if the owner chose email. |
| `onboarding.md` | `OS/_system/onboarding.md` |
| `adapter-gemini.md` | `OS/_system/adapters/gemini.md` |
| `gemini-settings.json` | `OS/.gemini/settings.json` (plus `includeDirectories` from answer 5) |
| `antigravity-rule.md` | `OS/.agents/rules/os.md` |
| `gitignore` | `OS/.gitignore`, written **last** in Phase A, after everything is copied from `_starter/` |

For apps the owner does not use, keep the row with App `none` (so "no task app" is recorded),
and drop rows only for things that do not apply at all.

Also:
- Copy `STARTER/skills/kata`, `garden`, `quarterly-review`, `sweep-inbox` **and
  `setup-personal-os`** into `OS/.agents/skills/`. The setup copy is how the owner adds areas
  later.
- Copy `STARTER/tools/os-search/` into `OS/tools/os-search/`, run `chmod +x
  OS/tools/os-search/os-search`, then `OS/tools/os-search/os-search reindex` once.
- From here on, nothing reads `_starter/`: some harnesses do not let the agent read files that
  `.gitignore` ignores.
- Fill `about-me.md` Basics from answers 1-2. Leave the rest of the profile for Phase B.
- Do **not** create empty folders. Folders appear when they get content.
- `git init` (if needed), check identity, `git add -A`, check `git status` (nothing from
  `_starter/` or `import/`), `git commit -m "Set up personal OS"`, push if a remote exists.

**Restart.** Tell the owner: "The skeleton is ready. Please start a new session in this folder
now, so the agent loads the OS rules and skills. If Gemini asks whether to trust the folder,
say yes. Then say: continue my OS setup." Check that `onboarding.md` shows `Phase A - scaffold`
as `done` and `Restart check` as `todo` before committing.

If the first message of the next session is about something else, answer it, then offer to
run the restart check before anything else in the OS.

**Restart check (the first step of the next session):**
1. Confirm the root `AGENTS.md` is loaded (you can state house rule 1 without opening the file)
   and the skills are found (list them). If not, read `_system/adapters/gemini.md` with the
   owner and fix the setting before going on.
2. **Inbox test:** ask the owner to capture "test from my phone" now the way they chose. Read
   the inbox. If the test line is there, remove it. If not after two tries, help them choose
   the other channel, or note in `connections.md` that captures are pasted into the session by
   hand, and adapt `sweep-inbox` expectations.
3. **Import test:** ask the owner to put any small file in `import/` (create the folder). Read
   it. If the file tool refuses because the file is ignored by git, read it with a shell
   command instead (`cat`; for a PDF, a text-extraction command if one is installed), with the
   owner's approval, and note in `_system/adapters/gemini.md` that imports are read that way.
   Then delete the test file.
4. Mark the restart check `done` and commit.

Tell the owner: "Now the important part: filling it. This takes a few sessions; we can stop
any time and pick up later."

## Phase B - fill

Work through the steps in `onboarding.md` in this order: **profile, goals**, then the owner's
areas in this order where present: **projects, family, pets, health, home, hobbies, finances,
career, travel**, then any custom areas. Profile and goals always come first; after that the
owner may pick any area next.

For each step, open `SETUP/questions/<area>.md` and follow it: opening dump, file, core
questions not yet answered, optional questions while the owner is engaged. For a custom area
with no question bank, use the same shape: an opening dump, then 5 core questions you write
from the charter sections (purpose, what good looks like, standing facts, a vision, how the OS
should help).

After each area's own interview (done or partial):
- Set the module's status in the root `AGENTS.md` to `active`. (Visions and goals written in
  the goals step do not change status; only the area's own interview does.) A skipped area
  stays `scaffolded`.
- Fill the area's line in `CONTEXT.md` if it sharpened.
- If the area is done, handle unfilled placeholders (see Placeholders). If partial, leave them:
  they mark what is left.
- Update `onboarding.md` (`done`, `partial` with notes, or `skipped`), then commit.

**Question banks shape the content inside the charter.** When a bank says "one section per
person" or "one section per animal", put those as `###` sections under the charter's
"Standing facts". Keep the charter's other sections.

**Close of Phase B:**
1. Finalise `focus.md` (drafted in the goals step): check it against what the area interviews
   taught, and fill every section (quarter, 1-3 items, maintained areas, not this quarter, how
   we will know).
2. Replace the "Who {{owner}} is" placeholder in the root `AGENTS.md` with 3-6 lines from the
   profile.
3. Show a one-screen summary: what the OS now knows, by area, in one line each, and the three
   biggest gaps (add them to `profile/about-me.md` "To learn over time").
4. Commit.

## Phase C - design the kata

Follow `SETUP/kata-design.md`. It produces `OS/_system/kata-template.md` and runs a first
dry-run kata.

## Close of setup

1. Teach the loop in five lines:
   - "When you start a session I will tell you in one line what is due: kata, inbox, pending
     items, quarterly review."
   - "Run the **kata** every <the day from `_system/kata-template.md`>."
   - "Run **quarterly-review** at the start of each quarter."
   - "Say **garden** whenever things feel messy; say **sweep my inbox** when you have captured things."
   - "Just talk to me about your life; I will keep the OS up to date as we go."
2. Tell the owner about the **open question** in the root `AGENTS.md` ("Old memories: an open
   design question"): the OS does not yet have a way to move old events and memories out. That
   is theirs to design once they have a year of data.
3. Ask: "Was anything in this setup confusing or broken?" If yes, write it to
   `_system/setup-feedback.md` so the person who gave you this kit can fix it.
4. Add a decision-log entry: "Onboarding complete", listing areas done and skipped.
5. Delete `_system/onboarding.md` and the `_starter/` folder, then run
   `tools/os-search/os-search reindex --full` so search no longer sees the kit. Skipped areas stay as gaps that
   the gap-question rule returns to over time.
6. Commit and push.

## Adding an area later

When the owner wants a new area (for example "add a travel area"):
1. Create `OS/life/<area>/AGENTS.md` from `SETUP/templates/module-charter.md`.
2. Add its row to the module map in the root `AGENTS.md` and its entry to `CONTEXT.md`. Status:
   `scaffolded`, or `active` straight away if step 3 runs now.
3. Run its interview from `SETUP/questions/<area>.md`, or the custom-area shape from Phase B,
   following "How to interview" and "Placeholders". Then set it `active`.
4. Ask whether it belongs in this quarter's focus; if yes, say that changes at the next
   quarterly review unless the owner wants it now.
5. Add a decision-log entry ("Added the <area> area"), and commit.
