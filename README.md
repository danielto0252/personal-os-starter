# Personal OS starter

Version 2026-12-12.

A starter kit for a **personal OS**: one private git repo of plain markdown that holds
everything about you (who you are, your goals, projects, health, family, pets, home, hobbies,
money, work, travel), plus a few rituals that keep it current. Your AI agent reads it and can
then coach and help you across all of it, because it knows the whole picture.

There is no app to install. The OS is markdown files and skills. Your agent is the interface.

**The OS is only as good as what it knows.** Most of the setup is an interview that fills it
with real context. Plan on two or three sessions of 30-45 minutes. You can stop any time and
pick up where you left off.

## What is inside

| Folder | What it is |
|---|---|
| `skills/setup-personal-os/` | The setup interview: builds the repo, fills it area by area, then helps you design your weekly review. Later, it adds new life areas. |
| `skills/kata/` | The weekly review. Its shape is designed by you during setup. |
| `skills/garden/` | Finds stale facts, drift, clutter, missing backups and stray secrets, and proposes fixes. |
| `skills/quarterly-review/` | Each quarter: look back, reflect, set goals and focus. |
| `skills/sweep-inbox/` | Routes things you captured on your phone into the right place. |
| `tools/os-search/` | Fast keyword search over the OS, so the agent reads only what it needs. Needs Python 3. |

Setup installs all of these into your OS folder (`.agents/skills/` and `tools/`).

## Before you start

- **Gemini CLI** or **Antigravity**, signed in.
- **git** and **Python 3** (`python3 --version`). macOS or Linux. On Windows, use WSL; plain
  Windows has not been tested.
- **Gemini CLI only:** agent skills may need to be turned on in your settings. Check the
  current Gemini CLI docs ("Agent Skills").
- **A private place to back up the repo**, for example a private GitHub repository. Setup asks
  for it. Your whole life will be in this folder; do not run it without a backup.
- **Check how your AI provider uses your data.** This OS will hold health, money and family
  details, and every session sends some of it to the model. Before you start, look at the data
  and privacy settings for your Google account and your Gemini / Antigravity plan, and choose
  what you are comfortable with (for example whether your conversations may be used to improve
  the product). This kit does not change those settings.

## Start

1. Get the kit, make a folder for your OS, and copy the kit into it as `_starter`:
   ```
   git clone <this repo's URL> ~/personal-os-starter
   mkdir ~/my-os
   cp -R ~/personal-os-starter ~/my-os/_starter
   rm -rf ~/my-os/_starter/.git
   cd ~/my-os
   ```
   Keep `~/personal-os-starter` as it is: `git pull` there gets kit updates later. Your OS in
   `~/my-os` becomes its own, separate repo.
   The agent can only read inside the folder you open, which is why the kit is copied inside.
   `_starter/` is ignored by git and deleted at the end of setup.
2. Open the folder in your agent:
   - **Gemini CLI:** run `gemini` in `~/my-os`. If it asks whether to trust the folder, say yes.
   - **Antigravity:** open `~/my-os` as a workspace.
3. Tell the agent:
   > Read `_starter/skills/setup-personal-os/SKILL.md` and follow it to set up my personal OS
   > in this folder.
4. Answer the questions. Talk freely: long, messy answers are better than short ones. Say
   "skip" to skip any question, and "let's stop here" when you are done for the day.
5. After the first part, the agent asks you to **start a new session** so it can load the OS
   rules. Do that, then say:
   > Continue my OS setup.
   It checks that everything loaded and tests your phone inbox before going on.
6. Each later session: open `~/my-os` and say "continue my OS setup" until it is finished.

**Documents for the agent to read** (a resume, a vet record): put them in `~/my-os/import/`.
That folder is never committed. Delete the files once the agent has read them.

## After setup

- **Just talk to your agent about your life** from inside the OS folder. It keeps the files up
  to date as you go, and tells you at the start of a session what is due.
- **Every week:** "run my kata".
- **Each quarter:** "run the quarterly review".
- **When things feel messy:** "garden".
- **When you have captured things on your phone:** "sweep my inbox".
- **New life area:** "add a <name> area to my OS".

## Something to design later: old memories

The OS is meant to stay the brain and the machinery, not a pile of every past event. After a
year or so, logs and finished projects will build up. How to move old memories somewhere else,
and what to keep behind, is left open on purpose: design it with your agent once you have real
data. The root `AGENTS.md` of your OS has the questions to start from.

## Privacy

- Keep the repo **private**. Never push it to a public remote.
- The OS never stores passwords, account numbers, ID numbers or door codes. It records where
  they are kept instead. If one slips in, `garden` flags it; change the secret itself, because
  git history keeps old versions.
- Set your agent to ask before running commands and before sending anything outside the repo.

## Updating the skills

When the kit changes, run `git pull` in `~/personal-os-starter`, then copy its
`skills/<name>/` folders over the ones in `~/my-os/.agents/skills/`, and `tools/os-search/`
over `~/my-os/tools/os-search/`. Your own files (`life/`, `profile/`,
`_system/kata-template.md`, logs) are never part of the kit, so they are untouched. Start a new
agent session afterwards so it loads the new skills.

## Ideas for later

- **Weekly brief:** once the OS has a few months of data, a short briefing delivered to you each
  week without opening a session: the week ahead, a focus check, and later a "this week last
  year" line. Needs a scheduler in your harness.
- Useful general skills to add: https://github.com/mattpocock/skills (for example `grill-me`,
  to stress-test a plan).
