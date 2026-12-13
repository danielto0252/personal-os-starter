---
name: quarterly-review
description: Run the quarterly review of this personal OS - look back over the quarter from the OS's own record and the kata log, reflect with the owner, then re-set goals and focus.md. Use when the owner says quarterly review, plan the next quarter, or review the quarter, and when the session-start status says a quarterly review is due.
---

# Quarterly review

The kata keeps the week on track; the quarterly review decides what the quarter is for.

**Which quarter:** the quarter named in `focus.md`. It is due once that quarter has ended and
`reviews/` has no file for it. If today is still inside it, say so and ask whether to run it
early. (An OS set up in late December with a Q1 focus has nothing to review on 1 January.) If more than one
quarter was missed, review only the latest and say plainly that older ones were skipped.

**First review of a year** (the quarter just ended is Q4): also read the year's other review
files in `reviews/`, and ask what the year taught against `profile/values-goals.md` "What a
good year looks like". Update that file. Nothing is moved or archived; see "Old memories" in
the root `AGENTS.md`.

## 1. Lookback - the OS drafts the facts

Before asking anything, gather what happened over the quarter:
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

1. Find every vision and goal:
   `grep -rn "^<!-- vision -->" --include="*.md" --exclude-dir=.agents --exclude-dir=_starter --exclude-dir=import --exclude-dir=archives .`
   and the same for `^<!-- goals -->`. The grep is the index. (`.agents/` holds the kit's
   templates, which contain the same markers.)
2. Score each goal against its tracker: hit, partly, missed. Say what the number was. Write the
   scores into the review file (step 4) **before** changing any goal block.
3. Walk the visions: does each still hold? New dreams enter as new visions.
4. Set next quarter's goals with the owner: at most one per area, each with a tracker that can
   be checked. Write them into the charters' goal blocks, replacing the old goal.
5. Re-write `focus.md`: 1-3 items that get attention, what is maintained, what is explicitly not
   this quarter, and how the next review will know.
6. Ask once: does the kata template still fit? Edit `_system/kata-template.md` if not.

## 4. Write back
- **The review file:** `reviews/<YYYY>-Q<n>.md`. Write it at the start of step 3 from the
  corrected digest and the reflection answers, then complete it here. It holds the corrected digest, the reflection answers in the owner's words, the carry
  verdicts, the old goals with their scores, the new goals and the new focus. It is the record
  of goals over time, so the charters only ever hold the current goal.
- Dated commits become tasks or reminders in the owner's task app (ask first). If the app is
  not reachable, add them to `_system/pending.md`.
- Durable self-knowledge goes to `profile/`.
- A decision-log entry: "Quarterly review <quarter>: focus set to ...".
- Commit and push.
