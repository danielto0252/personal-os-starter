---
name: garden
description: Audit this personal OS for drift, stale facts and clutter, propose fixes, apply only what the owner approves, and log the run. Runs a generic pass, then the OS's own checks in GARDEN.md. Can be scoped to one area or path. Use when the owner says garden, clean up the OS, check for stale things, or when the kata runs its sweep.
---

# Garden

Keeps the knowledge that is already written clean. Two halves: **this skill is the ritual**
(scope, propose, confirm, log); **`GARDEN.md` at the repo root holds the checks** for this OS.
Never copy the checks into this file.

## 1. Scope
- An argument that is a real path (`garden life/pets/`) is the scope.
- An argument that names an area (`garden health`) resolves through the module map in the root
  `AGENTS.md`. If unclear, ask.
- Called from the kata: the files changed in the kata window, plus the whole-repo checks that
  are cheap (freshness, map matches reality).
- No argument: the whole repo, excluding `archives/`, `.git/`, `.agents/` (the installed
  skills and their templates), `_starter/` and `import/`. Every check below uses this scope.

## 2. Generic pass (every run)
- **Junk (SAFE tier, may be removed without asking):** empty files, `.DS_Store`, editor swap
  files, broken symlinks.
- **Broken links:** relative markdown links whose target does not exist.
- **Orphans:** markdown files that no other file links to (a link to their folder counts),
  excluding charters, root files, logs, `_system/` files, `reviews/` files, the inbox file
  and tool READMEs. Propose linking or
  archiving.
- **Empty structure:** folders with no files, and charter sections that are still only a
  template placeholder (`{{...}}`). While `_system/onboarding.md` exists, placeholders in areas
  not yet `done` are expected: skip them. Sections marked `(not yet known)` are deliberate:
  never flag them as hollow.
- **Pending list:** lines in `_system/pending.md` older than 14 days: ask whether they were done.
- **Backup:** if `connections.md` names a backup remote, check `git status -sb` and the date of
  the last pushed commit (`git log -1 --format=%cs origin/HEAD` or the tracked branch). Flag
  unpushed commits older than 7 days. If there is no remote, flag it once per run.
- **Untracked documents:** files in `import/` older than 30 days: ask whether to delete them.
- **Secrets check:** anything that looks like a password, a long digit string that could be an
  account or ID number, or an API key. Flag it at the top of the report; propose replacing it
  with "kept in <place>". **Removing it from the file is not enough:** it stays in git history
  and on the remote. Tell the owner to change the secret itself (new password, new card) where
  that is possible. Offer to rewrite git history only if the owner asks, and explain that it
  needs a force-push to the remote.

## 3. Project checks
Read `GARDEN.md` and run each check in it against the scope.

## 4. Report, then confirm
Show one list, most important first. Each finding: file and line, what is wrong, the proposed
fix (edit / archive / delete / ask the owner). Group by check. Then ask which to apply:
"all", a list of numbers, or "none". SAFE-tier junk may be removed before asking; say what was
removed.

**Never delete knowledge without approval.** When unsure, archive to `archives/<year>/`.

## 5. Apply and log
Apply the approved fixes. Append to `_system/garden-log.md` (create it on first run with a
`# Garden log` header):

```
## YYYY-MM-DD - <scope>
Findings: <n>. Fixed: <list>. Declined: <list>. Notes: <anything that recurs>.
```

If the same kind of finding has now appeared in two runs, propose adding a check for it to
`GARDEN.md`. Commit: `git commit -m "garden: <scope>"`.
