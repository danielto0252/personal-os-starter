---
name: kata
description: Run the weekly review (the kata) of this personal OS - recap the week from the OS's own record, check focus, set a stance per area, route captures, ask one gap question, and log it. Its shape comes from _system/kata-template.md. Use when the owner says kata, weekly review, or review my week.
---

# Kata - the weekly review

A short, fixed-time look at the week behind and a stance for the week ahead. **The shape
(day, window, sections, length, output) is the owner's**, in `_system/kata-template.md`. This
skill is the engine that runs it. If the template is missing, say so and offer to design one
with the owner first (the steps are in the setup skill's `kata-design.md`; if that is not
available, ask for day, window and sections one at a time and write the template).

## 1. Resolve the window (before anything else)

**Dry run** (asked for by name, for example during setup): the window is the 7 days ending
today, the refuse and long-gap rules do not apply, and the entry heading ends with
`(dry run)`. Dry-run entries never count as real entries for any rule below.

Read the template's day and window, and the last real entry in the kata output.
- **Candidate window:** the most recent complete window that ends on or before today.
- **Refuse, already done:** if the output already has a real entry for that window, say which
  window and stop.
- **Long gap:** if the last real entry is more than 14 days old, cover at most the last two
  windows, and say plainly that older weeks were dropped.
- Otherwise proceed with the window. State it in one line: "Kata for 2027-01-03 to 2027-01-10."

## 2. Sweep

Run the `garden` skill scoped to what changed in the window (it reads `GARDEN.md`). Keep its
findings for the recap; fix only what the owner approves.

## 3. Draft from the record - never a blank page

Before asking the owner anything, gather what happened in the window from the template's recap
sources. Always:
- `git log --since=<start> --until=<end> --stat` in the OS repo.
- New entries in `decisions/log.md` in the window.
- Changed module files: what moved (goals, trackers, standing facts).
- `focus.md` and each focus goal's tracker.
Plus the calendar and task app if the template lists them and the harness can reach them
(read only). **Exclude anything dated after the window end.**

## 4. Run the sections

Work through the template's sections in order, following each section's rule. For each one,
show the draft, let the owner correct or add, then move on. Keep the whole kata within the
template's length cap (the owner's answers do not count toward it).

**Stance** and **Capture and pending** always run, even if the template lacks them: other
rituals depend on them. Add them at the end if missing, and tell the owner.

Standard behaviours for common sections:
- **Wins:** a durable win gets filed to its module (career wins to career, and so on).
- **Focus check:** one line per focus item: on track, behind or ahead, with the number.
- **Stance:** one priority per active area. A stance is for the week; it does not change goals
  or focus. If the owner starts reshaping a goal, say that belongs to the quarterly review.
- **Capture and pending:** route each item to its home: an event to the calendar, a to-do to
  the task app, a fact to its module. Ask before creating anything in another app; if the app is
  not reachable, add the item to `_system/pending.md`. Then, if `_system/pending.md` has older
  items, ask which were added and delete those lines.
- **One question:** pick a real gap (the profile's "To learn over time" list, a thin charter
  section). Skippable. File the answer immediately and say where. If there is no real gap,
  skip the section; never invent a question.

## 5. Log and close

Append the entry to `_system/kata-log.md` (create it with a `# Kata log` header if missing):

```
## Kata YYYY-MM-DD
Window: <start> to <end>
<one short block per section, in order>
Scored vs last stance: <for each area in the last real entry's stance: done / partly / not;
  or "no previous stance">
```

The "Scored vs last stance" line is what the quarterly review reads to see follow-through.

Then commit (`git commit -m "kata: <end date>"`) and offer to push.
