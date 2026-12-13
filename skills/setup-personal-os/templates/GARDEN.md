# GARDEN.md

This OS's own drift, staleness and clutter checks. The `garden` skill runs these after its
generic pass. The skill owns the ritual (scope, propose, confirm, log); this file owns
**what counts as a problem here**. Add a check when the same kind of drift shows up twice.

## Operating contract
- **Propose, then confirm.** Every fix is shown to the owner first. Only items marked SAFE
  (pure junk: empty files, `.DS_Store`, broken symlinks) may be removed without asking.
- **Never delete knowledge silently.** Archive to `archives/<year>/` when in doubt.
- **Log every run** to `_system/garden-log.md`: date, scope, findings, what was fixed.

## Checks

### 1. Freshness
For every module charter and profile file: when was it last changed (`git log -1 --format=%cs -- <file>`)?
Flag an **active** module not touched in 60 days, any profile file not touched in 120 days, and a
`focus.md` whose quarter has ended.
Propose one question to refresh it, not a rewrite.

### 2. Staleness anchors
Search for dated claims: "as of", "currently", "right now", "this month", "next week", and
dates in the past attached to future-tense words ("will", "plans to", "due"). Each past-due
claim is a finding: ask whether it happened, then update or remove it.

### 3. One fact, one home
Look for the same fact stated in two files (the same number, date or decision in different
words). Keep it in the most specific home and replace the other with a pointer.

### 4. Archive or delete
Files and sections that no longer earn their place: finished plans, abandoned ideas, notes
about a past situation. Propose archive (maybe useful later) or delete (dead; git remembers).

### 5. The glossary holds no state
`CONTEXT.md` holds definitions only. Flag dates, statuses or progress words there and move
them to the module they describe.

### 6. Replaced decisions carry a banner
Every decision in `decisions/log.md` that a later entry replaces has a
`**Superseded by YYYY-MM-DD.**` line. Then check the files downstream: anything still stating
the old decision as true is a finding.

### 7. Map matches reality
The module map in the root `AGENTS.md` lists every folder in `life/` and nothing else, with the
right status. `connections.md` lists every app the modules mention.

## When to run it
Inside every kata (the sweep step), and on demand: "garden" or "garden <area>".
