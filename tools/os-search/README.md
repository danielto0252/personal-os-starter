# os-search

Keyword search over this OS's markdown (SQLite FTS5, Python 3 standard library only).

```
tools/os-search/os-search "dog vaccines"              # default command is query
tools/os-search/os-search query doctor                # one word that is also a command: say query
tools/os-search/os-search --module life/home "boiler"
tools/os-search/os-search --include-archived "2026 review"
tools/os-search/os-search --json "budget"
tools/os-search/os-search reindex [--full]
tools/os-search/os-search stats
tools/os-search/os-search doctor
```

Each result is `path:L<start>-<end>` plus the section heading and a snippet. Read only that
line range instead of the whole file.

- The index lives in `.os-search/` at the OS root. It is a cache: it is in `.gitignore`, and
  you can delete it any time; `reindex --full` rebuilds it.
- Freshness is checked on every query, so there is no hook or schedule to maintain.
- One chunk per heading section. Matches in headings rank above matches in body text.
- All words must match; if nothing does, any word may match.
- `archives/` is skipped unless you pass `--include-archived`.

Tests: `python3 -m unittest discover -s tools/os-search/tests`
