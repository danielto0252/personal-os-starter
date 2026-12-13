---
name: quarterly-review
description: Run the quarterly review of this personal OS - look back over the quarter from the OS's own record and the kata log, reflect with the owner, then re-set goals and focus.md. In annual mode (at the year boundary) it also reviews the whole year and moves the year's logs to the durable home. Use when the owner says quarterly review, annual review, year review, or plan the next quarter.
---

# Quarterly review (and annual mode)

The kata keeps the week on track; the quarterly review decides what the quarter is for. The
annual review is the quarterly review with a wider lens plus the year-end consolidation.

**Pick the mode first.** If the quarter being reviewed ends the calendar year (or the owner
asks for an annual review), run **annual** mode: it includes the quarterly, so never run both.
Say which mode you are running. If today is still inside the quarter being reviewed, say so
and ask whether to run it early.

## 1. Lookback - the OS drafts the facts

Before asking anything, gather what happened over the quarter (annual: the year):
- `git log --since=<start> --until=<end>` in the OS repo.
- `decisions/log.md` entries in the range.
- Each goal's tracker: its value now versus at the start of the range.
- The kata log, every entry in the range:
  - **Follow-through:** from each entry's "Scored vs last stance" line, per area.
  - **Carried items:** stance items that recur in substance in 3 or more entries without being
    done. Match on meaning, not wording.
  - **Silent areas:** focus areas or active goals that never appeared in a stance.
  - **Wins:** every recorded win.
- The calendar and task app over the range, if the harness can reach them (read only).
**Exclude anything dated after the range end, then check the dates yourself before showing.**

Show the digest. The owner corrects what is wrong or missing, and confirms which carried items
are really one item.

## 2. Reflection - the owner makes the meaning

Ask in rounds, one question at a time, up to 3 rounds of 3-5 questions. **Open from the
patterns in the digest**, not a fixed script ("The garden project carried through 6 katas - was
it the plan or the time?"). Follow the answers. Before closing, make sure these were touched:
what went well and why; what stalled, and was it the plan or the execution; what surprised
you; what you are carrying forward and **what you are dropping**.

Every confirmed carried item leaves with one verdict: **commit with a date**, **hand off**, or
**drop**. Re-committing needs one sentence on what is different this time.

## 3. Look ahead - goals, visions, focus

1. Find every vision and goal: `grep -rn "^<!-- vision -->" --include="*.md" .` and the same
   for `^<!-- goals -->`. The grep is the index.
2. Score each goal against its tracker: hit, partly, missed. Say what the number was.
3. Walk the visions: does each still hold? New dreams enter as new visions.
4. Set next quarter's goals with the owner: at most one per area, each with a tracker that can
   be checked. Write them into the charters' goal blocks.
5. Re-write `focus.md`: 1-3 items that get attention, what is maintained, what is explicitly not
   this quarter, and how the next review will know.
6. Ask once: does the kata template still fit? Edit `_system/kata-template.md` if not.

## 4. Write back
- The review itself: a new file `reviews/<YYYY>-Q<n>.md` (annual: `reviews/<YYYY>-annual.md`)
  holding the corrected digest, the reflection answers in the owner's words, the carry
  verdicts, goal scores and the new focus. Reviews stay in the repo (searchable) for the year;
  annual mode moves them to the durable home with the logs.
- Dated commits become tasks or reminders in the owner's task app (ask first).
- Durable self-knowledge goes to `profile/`.
- A decision-log entry: "Quarterly review <quarter>: focus set to ...".
- Commit and offer to push.

## Annual mode only - year-end consolidation

Run after step 4 (so `reviews/<YYYY>-annual.md` exists). Running logs and the year's reviews
live in the repo for one year, then move to the **durable home** named in `connections.md`. The
repo keeps only what is live.

**Naming in the durable home:** one folder per year, `<durable home>/<YYYY>/`. Each moved file is
named for its path with `/` turned into `-` and the year added: `decisions/log.md` becomes
`decisions-log-2026.md`, `_system/kata-log.md` becomes `kata-log-2026.md`. Moved files keep their
marker line; the grep below skips the durable home when it is inside the repo.

1. **Widen the reflection:** read the year's quarterly reviews in `reviews/` together; ask what
   the year taught, against `profile/values-goals.md` "What a good year looks like". Update that file.
2. **Find the year's logs by marker, not by memory:**
   `grep -rl "^<!-- log-lifecycle: annual -->" --include="*.md" . | grep -v "^./archives/"`
3. **For each marked file:**
   - Distill the year's patterns (what recurred, what was followed through, what slipped) into
     `reviews/<YYYY>-annual.md`.
   - **Move** the full year's content to the durable home under the naming rule above. Never edit
     anything already there.
   - Reset the file in the repo to its header: everything above the first dated entry (the
     marker, the title, the format notes and any `---` line).
   - **Carry forward what is still live**, right after the header:
     - `decisions/log.md`: a short `## Still in force from <YYYY>` list, one line per decision that
       still binds, each with its date and the archive file name. Then fix any pointer in the
       modules that pointed into the old log.
     - Kata log: copy the last real entry's stance block, headed `## Carried stance from <YYYY>`,
       so the first kata of the new year can score against it.
     - Other logs: only anchors the OS still computes from (for example a last-done date).
   One copy, never two: apart from the carried lines, the year's content lives only in the
   durable home.
4. **Reviews:** after the annual review file is complete, move the year's `reviews/<YYYY>-*.md`
   files to the durable home too.
5. **Goals and focus:** after the look-ahead decided what carries forward, move last year's goal
   blocks' history into the annual review file before it moves. The charters keep only the new goals.
6. **Calendar:** propose the year's recurring dates from the modules (birthdays, anniversaries,
   pet medicines and vet visits, car and home maintenance, renewals). Create them only after the
   owner approves the list. If the calendar is not reachable, put the approved list in
   `_system/pending.md`.
7. **Garden:** run `garden` over the whole repo once the move is done.
8. Decision-log entry (in the freshly reset log): "Year <YYYY> consolidated to <durable home>".
   Commit.
