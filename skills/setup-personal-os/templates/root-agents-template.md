# {{owner}}'s OS

{{owner}}'s personal operating system: a knowledge base about {{owner}} plus repeatable
workflows that an AI agent reads and acts on. Its job is to know {{owner}} across every part
of life and help them **improve** in each. One central place, not a dozen scattered tools.

There is no app. The OS is organized markdown plus a few skills. The agent is the interface.

---

## Who {{owner}} is (summary)

{{Three to six lines from the profile: work, where they live, the people and animals in their
life, what they are focused on now. Depth lives in profile/.}}

Depth lives in [`profile/`](profile/). Read it for context; keep it current.

## What this OS is (and is not)

- **Knowledge base first.** Facts, decisions, plans and pointers about {{owner}}. Coaching and
  assistance grow on top of it. The more it knows, the more useful it is.
- **Coach and assistant.** Retrieve, connect facts across life areas, run the rituals, produce
  things (plans, summaries, drafts), and suggest the next move.
- **Knowledge and pointers, not file storage.** Big documents (PDFs, photos, records) stay
  where they live. The OS holds a one-line pointer to them.
- **Plain markdown and git.** This repo is the single source of truth about {{owner}}. Git
  history is the undo button and the record of how their thinking changed.

## Module map

One life area = one folder under [`life/`](life/) with its own `AGENTS.md` charter. The agent
loads the nearest charter when it works in that folder.
Status: _active_ = being worked now; _scaffolded_ = charter written, little content yet.

| Module | Status | Covers |
|---|---|---|
{{one row per area: | [`area/`](life/area/) | status | one line |}}

## Where things live

| Surface | Holds |
|---|---|
| [`CONTEXT.md`](CONTEXT.md) | Glossary: what words mean in this OS. Definitions only, no state. |
| [`focus.md`](focus.md) | This quarter's focus: what gets attention and what does not. Set by the quarterly review. |
| [`connections.md`](connections.md) | Every app and service the OS can reach or defers to. |
| [`decisions/log.md`](decisions/log.md) | Append-only record of decisions and why. |
| The inbox named in [`connections.md`](connections.md) | Phone captures waiting to be sorted by `sweep-inbox`. |
| [`profile/`](profile/) | Who {{owner}} is: about, values and goals, principles. |
| [`life/`](life/) | The life-area modules. |
| [`tools/`](tools/) | Helper tools, such as `os-search`. |
| `reviews/` | Quarterly reviews, one file each. Created on first use. |
| `archives/` | Old things kept out of the way. Created on first use. |
| [`_system/`](_system/) | OS internals: kata template and log, garden log, pending list, adapters. |
| `import/` | Documents dropped in for the agent to read. Ignored by git; delete after use. |
| [`GARDEN.md`](GARDEN.md) | This OS's own drift and clutter checks, run by `garden`. |

## House rules (how the agent behaves here)

1. **Self-maintain.** When you learn something durable about {{owner}}, write it to the right
   file in this session. Never make {{owner}} do data entry. Say in one line where you filed it.
2. **Ask one gap question at wrap-up.** When a session exposed a real gap (a preference you
   needed and did not have), ask 1-2 skippable questions at the end and file the answers.
   Never invent a question to fill the slot.
3. **Tool boundary.** Calendar, reminders, tasks, email and photos stay in their own apps.
   Read and write through those apps; never keep a second copy here that can drift.
4. **Confirm before anything outward-facing** (sending, posting, sharing, booking, paying).
   Notes, plans and synthesis inside this repo need no permission.
5. **Log meaningful decisions** to `decisions/log.md`: Decision, Why, Alternatives.
6. **Stay lean.** Create a file only when it holds real content. No empty folders or stubs.
   Archive or delete what stops being useful.
7. **One fact, one home.** Each fact lives in exactly one file. Elsewhere, point to it.
8. **Fix small things now.** A stale line or a wrong pointer gets fixed in the session that
   found it, not written down as a task.
9. **Name things plainly.** File and folder names say what the thing is. No clever names.
10. **Privacy.** Never store passwords, account numbers, ID numbers or other secrets; store
    where they are kept instead. Be careful with other people's private details. Push only
    to a private remote.
11. **Sync visibly.** Pull at the start of real work; offer to commit and push at wrap-up.
12. **Search before reading.** For "what do we know about X", run
    `tools/os-search/os-search query "X"` first and read only the returned line ranges.
13. **Status at session start.** In the first reply of a session, say in one line what is due,
    and nothing if nothing is:
    - kata overdue (last real entry in `_system/kata-log.md` older than 8 days; if there is no
      real entry yet, 8 days after setup finished);
    - inbox entries waiting (the inbox named in `connections.md`);
    - lines in `_system/pending.md`;
    - quarterly review due (the quarter named in `focus.md` has ended and `reviews/` has no file
      for it; the same rule as the `quarterly-review` skill).
    Example: "Due: kata (10 days), 3 inbox entries, quarterly review for Q1." Then answer the
    owner's actual message.

## Rituals (skills in `.agents/skills/`)

| Skill | When | Does |
|---|---|---|
| `sweep-inbox` | Start of a session, when the inbox has entries | Routes each phone capture to its home |
| `kata` | {{kata day}} each week | Weekly review, shaped by `_system/kata-template.md` |
| `garden` | On demand, and inside each kata | Finds drift, stale facts and clutter; proposes fixes |
| `quarterly-review` | Start of each quarter | Lookback, reflection, new focus and goals |
| `setup-personal-os` | To add a new life area | Creates the charter and runs the area's interview |

## Old memories: an open design question

This OS is meant to stay the **brain and the machinery**: what is true now, what matters, and
how the agent helps. It is not meant to grow forever with every past event and finished log.
Logs (the kata log, the decision log, the garden log, finished project notes) will pile up.

**Not designed yet, on purpose.** After about a year of real use, decide with the agent:
- What counts as an "old memory" here (finished events, past years' logs, closed projects)?
- Where should it go instead (a notes app, a cloud folder, a separate archive repo)?
- What stays behind so the OS keeps working (still-binding decisions, last-done dates, the latest stance)?
- When does it happen (once a year, at a quarterly review)?

Until then: keep everything, let `garden` archive what is clearly dead, and note in
`decisions/log.md` when the pile starts to slow things down. That is the signal to design this.
