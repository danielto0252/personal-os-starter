---
name: sweep-inbox
description: Sweep the personal OS capture inbox (a synced inbox.md or an email label, per connections.md) and route every entry to its home - a module fact, the decision log, the calendar or task app, or discard. Use at the start of a session when the inbox has entries, or when the owner says sweep my inbox, check my captures, or process my inbox.
---

# Sweep the inbox

The inbox lets the owner capture a thought from their phone the moment it happens. This
skill empties it into the OS. The inbox is a **queue, not a log**: after a sweep it is empty.

## 1. Read the inbox
`connections.md` names the channel:
- **Synced file:** read `inbox.md` at the path given. If the harness cannot reach that path in
  this session, say so in one line, point to "Workspace and trust" in
  `_system/adapters/gemini.md`, and stop.
- **Email label:** search the owner's mail for the label given. Read only, except for the
  relabelling in step 3.
If it is empty, say "Inbox empty" in one line and stop.

## 2. Route every entry
For each entry, pick one home per part. An entry that holds two things (a fact and a to-do,
like "dog sick after new chew, ask vet") is split, and each part is routed. If the calendar or
task app is not reachable, add the item to `_system/pending.md` and tell the owner.

| The entry is | Home |
|---|---|
| A durable fact about the owner | `profile/` (the right file and section) |
| A fact about an area (a vet date, a new hobby goal, a car repair) | That module's charter or file |
| A decision, with or without the why | `decisions/log.md` (ask for the why if missing) |
| Something with a date and time | The calendar (ask before creating) |
| A to-do | The owner's task app (ask before creating) |
| An idea for later, not a commitment | The module's "Ideas" list |
| A question for the OS to look into | Answer it now if quick; otherwise the module's notes |
| Noise, already done, or a duplicate | Discard |

Rules:
- **One fact, one home.** If the fact already exists, update it there; never add a second copy.
- **Never store secrets** even if a capture contains one. Record where it is kept instead and
  tell the owner the capture contained one.
- **Confirm only when routing is unclear.** Do not stall on obvious entries.
- Date anything that can go stale.

## 3. Drain and report
- **Synced file:** remove each routed entry below the `---` line, leaving the header. Never
  delete the file.
- **Email label:** remove the inbox label from each processed message and add a "done" label if
  the owner has one. Never delete mail.

Report one line per entry: `<capture, shortened> -> <where it went>`.
Commit: `git commit -m "sweep inbox: <n> entries"`.
