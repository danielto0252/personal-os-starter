# Phase C - design the kata

The kata is the owner's weekly review: a short, fixed-time look back at the week and a
stance for the next one. The `kata` skill does the mechanics; **this walk-through designs the
shape**, so the kata fits the owner instead of a generic template. It runs after Phase B, so
it can use the owner's real areas, goals and focus.

Open with: "Last step: let's design your weekly review, the kata. It takes about 15 minutes a
week. I'll suggest a default for each choice; just say yes or change it."

Ask one decision at a time. Each has a recommended default.

## 1. Day and window
"Which day do you want to do it? I suggest Sunday, looking back over Sunday to Sunday."
Record: day, and the window as "<day> to <day>".

## 2. Sections
Show the default menu with a one-line description each, then ask what to keep, drop, reorder
or add. Sections marked **fixed** cannot be dropped, because other rituals read them; say so
if the owner tries. The owner may still reword or reorder them.

**Default sections, in order:**
1. **Since last kata** - what happened this week, drafted by the agent from the OS's own record
   (never a blank page). The owner corrects it.
2. **Wins worth keeping** - 1-3 things that went well. Durable ones get filed (career wins to
   the career module, and so on).
3. **Focus check** - for each item in `focus.md`, one line: on track, behind, or ahead, with
   the tracker number where there is one.
4. **The week ahead** - what is coming: dated items from the modules and the calendar if
   reachable.
5. **Stance by area** (fixed) - one priority for the coming week per active area. Short. The next
   kata scores it, and the quarterly review reads the follow-through.
6. **Capture and pending** (fixed) - anything to file, schedule or remind; each item goes to its
   home (calendar, task app, a module file). Also clears `_system/pending.md`: ask which items
   the owner has added to their apps.
7. **One question** - one gap question from the profile's "To learn over time" list or a thin
   charter section. Skippable.

**Optional extras to offer by name** (suggest only the ones that match the owner's areas):
- **Gratitude** - three things the owner is grateful for this week.
- **Metric check** - a number per week the owner wants to watch (runs, dog walks, pages read,
  money saved). Ask which, and where the number comes from.
- **Pet check** - medicines and vet dates due in the next two weeks (needs the pets module).
- **Family check-in** - who the owner has not been in touch with against their rhythm targets
  (needs the family module).
- **Maintenance due** - home and car items due soon (needs the home module).

For every section the owner adds that is not on these lists, ask: "What goes in it, and where
does the agent get it from?" Write that as the section's rule.

## 3. Sources for the recap
"For the recap, I'll read what changed in the OS this week (git history, the decision log,
module files). Can your agent also reach your calendar or task app? If so, I'll include them."
Record the list. Only include sources the harness can actually reach; check `connections.md`.

## 4. Output
Every kata is appended to one running log, `_system/kata-log.md`, newest at the bottom. (One
file is easy to search and to read back at the quarterly review.)

## 5. Length
"How long should a kata be? I suggest one screen, about 300 words, excluding your answers."

## Write the template

Create `OS/_system/kata-template.md`:

```
# Kata template

Designed YYYY-MM-DD in setup. Change it any time; the quarterly review asks once whether it
still fits.

- **Day:** <day>
- **Window:** <day> to <day>
- **Output:** _system/kata-log.md
- **Length cap:** <n> words
- **Recap sources:** <list>

## Sections, in order
1. **<name>** - <rule: what goes in it, and where it comes from>.
...
```

Create `OS/_system/kata-log.md` with a `# Kata log` header if it does not exist.

## Dry run

Run the `kata` skill now in **dry run** mode (it is in `OS/.agents/skills/kata/`): the window
is the last 7 days, so it sees everything Phase B collected. Then ask: "What would you change?"
Adjust the template from the answer and, if the change was large, run it once more. **Two
rounds at most.**

Replace `{{kata day}}` in the root `AGENTS.md` (rituals table) with the chosen day.

Finish: add a decision-log entry "Kata designed" with the day and the sections, then go
straight to the close of setup (it commits).
