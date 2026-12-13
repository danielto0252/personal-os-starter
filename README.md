# Personal OS starter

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
| `skills/setup-personal-os/` | The setup interview: builds the repo, fills it area by area, then helps you design your weekly review. Run once (over a few sessions). |
| `skills/kata/` | The weekly review. Its shape is designed by you during setup. |
| `skills/garden/` | Finds stale facts, drift and clutter, and proposes fixes. |
| `skills/quarterly-review/` | Each quarter: look back, reflect, set goals and focus. Annual mode in January also moves the year's logs out to long-term storage. |
| `skills/sweep-inbox/` | Routes things you captured on your phone into the right place. |
| `tools/os-search/` | Fast keyword search over the OS, so the agent reads only what it needs. Needs Python 3. |

Setup copies the four ritual skills and the search tool into your OS. This starter folder is
only needed during setup.

## Before you start

- **Gemini CLI** or **Antigravity**, signed in.
- **git** and **Python 3** (`python3 --version`).
- **Gemini CLI only:** agent skills may need to be turned on in your Gemini settings. Check the
  current Gemini CLI docs ("Agent Skills") for the setting.
- A private place to back up the repo later (a private GitHub repo, for example). Optional.

## Start

1. Put this starter folder somewhere permanent, for example `~/personal-os-starter`.
2. Make an empty folder for your OS and open it in your agent:
   ```
   mkdir ~/my-os && cd ~/my-os && gemini
   ```
   In Antigravity, open the empty folder as a workspace.
3. Tell the agent:
   > Read `~/personal-os-starter/skills/setup-personal-os/SKILL.md` and follow it to set up my
   > personal OS in this folder.
4. Answer the questions. Talk freely: long, messy answers are better than short ones. Say
   "skip" to skip any question, and "let's stop here" when you are done for the day.
5. To continue later, open the same folder and say:
   > Continue my personal OS setup using `~/personal-os-starter/skills/setup-personal-os/SKILL.md`.

## After setup

- **Just talk to your agent about your life** from inside the OS folder. It keeps the files up
  to date as you go.
- **Every week:** "run my kata".
- **Each quarter:** "run the quarterly review". In January: "run the annual review".
- **When things feel messy:** "garden".
- **When you have captured things on your phone:** "sweep my inbox".

## Privacy

- Keep the repo **private**. Never push it to a public remote.
- The OS never stores passwords, account numbers, ID numbers or door codes. It records where
  they are kept instead.
- Set your agent to ask before running commands and before sending anything outside the repo.

## Ideas for later

- **Weekly brief:** once the OS has a few months of data, a short briefing delivered to you each
  week without opening a session: the week ahead, a focus check, and later a "this week last
  year" line. Needs a scheduler in your harness.
- Useful general skills to add: https://github.com/mattpocock/skills (for example `grill-me`,
  to stress-test a plan).
