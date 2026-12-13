# Connections

Every app and service the OS can reach, or defers to. This table is the source of truth for
"where does X live". When an app owns something (a calendar owns the schedule), the OS reads
and writes through that app and never keeps its own copy (house rule 3).

| What | App or service | How the agent reaches it | Access | Notes |
|---|---|---|---|---|
| Schedule | {{calendar app}} | {{connector / CLI / not reachable, owner relays}} | {{read / read-write}} | |
| Tasks and reminders | {{task app}} | {{...}} | {{...}} | |
| Notes | {{notes app}} | {{...}} | {{...}} | |
| Documents | {{drive or folder}} | {{...}} | read only | Pointers only, never copies |
| Phone capture inbox | {{synced inbox.md path, or email label}} | {{...}} | read-write | Swept by `sweep-inbox`: entries are removed (file) or relabelled (email) |
| Backup | {{private remote host, or "none yet"}} | {{git push, or "none yet"}} | {{read-write, or "not reachable: owner relays" until a remote exists}} | `garden` checks the last push |

**Access words** (use only these):
- **read-write** - the agent can read and change it (still asks before outward actions).
- **read only** - the agent can read but never changes anything there.
- **write new files only** - it may add, but never edit or delete, what is already there.
- **not reachable: owner relays** - the agent cannot connect; the owner passes things on.
  Items the owner must add go to `_system/pending.md`.

List every outside service a module relies on (banks, vet portal, fitness app), not only the
core apps, so `garden` can check the map.
