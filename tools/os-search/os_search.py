"""Keyword search over a personal OS's markdown, using SQLite FTS5.

The index is a cache, never a source of truth: delete it any time and run `reindex`.
Every result is `path:L<start>-<end>` so the agent reads only that range.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
from dataclasses import dataclass
from pathlib import Path

SCHEMA_VERSION = 1
INDEX_DIR = ".os-search"
SKIP_DIRS = {".git", ".os-search", ".agents", ".gemini", "node_modules", "tools", "_starter", "import"}
ARCHIVE_DIR = "archives"
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")


@dataclass
class Chunk:
    path: str
    start: int  # 1-based, inclusive
    end: int  # 1-based, inclusive
    heading: str
    text: str


def chunk_markdown(path: str, text: str) -> list[Chunk]:
    """Split a markdown file into one chunk per heading section.

    Text before the first heading is its own chunk, titled with the file name.
    Headings inside fenced code blocks do not start a new chunk.
    """
    lines = text.splitlines()
    chunks: list[Chunk] = []
    start, heading = 1, Path(path).stem
    in_fence = False

    def close(end: int) -> None:
        body = "\n".join(lines[start - 1 : end])
        if body.strip():
            chunks.append(Chunk(path, start, end, heading, body))

    for i, line in enumerate(lines, start=1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        m = None if in_fence else HEADING.match(line)
        if m and i > start:
            close(i - 1)
            start, heading = i, m.group(2)
        elif m:
            heading = m.group(2)
    if lines:
        close(len(lines))
    return chunks


def find_root(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).resolve()
    if os.environ.get("OS_ROOT"):
        return Path(os.environ["OS_ROOT"]).resolve()
    # Installed at <root>/tools/os-search/os_search.py
    return Path(__file__).resolve().parent.parent.parent


def iter_markdown(root: Path, include_archived: bool) -> list[Path]:
    found = []
    for dirpath, dirnames, filenames in os.walk(root):
        rel = Path(dirpath).relative_to(root)
        dirnames[:] = sorted(
            d
            for d in dirnames
            if d not in SKIP_DIRS and not (d == ARCHIVE_DIR and rel == Path(".") and not include_archived)
        )
        for name in sorted(filenames):
            if name.endswith(".md"):
                found.append(Path(dirpath) / name)
    return found


class Index:
    def __init__(self, root: Path):
        self.root = root
        (root / INDEX_DIR).mkdir(exist_ok=True)
        self.db_path = root / INDEX_DIR / "index.db"
        self.db = sqlite3.connect(self.db_path)
        self._ensure_schema()

    def _ensure_schema(self) -> None:
        version = self.db.execute("PRAGMA user_version").fetchone()[0]
        if version != SCHEMA_VERSION:
            self.db.executescript(
                """
                DROP TABLE IF EXISTS files;
                DROP TABLE IF EXISTS chunks;
                CREATE TABLE files (path TEXT PRIMARY KEY, mtime REAL, size INTEGER);
                CREATE VIRTUAL TABLE chunks USING fts5(
                    heading, text, path UNINDEXED, start UNINDEXED, end UNINDEXED,
                    tokenize = 'porter unicode61'
                );
                """
            )
            self.db.execute(f"PRAGMA user_version = {SCHEMA_VERSION}")
            self.db.commit()

    def reindex(self, full: bool = False) -> dict:
        if full:
            self.db.execute("DELETE FROM files")
            self.db.execute("DELETE FROM chunks")
        on_disk = {}
        for p in iter_markdown(self.root, include_archived=True):
            st = p.stat()
            on_disk[p.relative_to(self.root).as_posix()] = (st.st_mtime, st.st_size)
        known = {row[0]: (row[1], row[2]) for row in self.db.execute("SELECT path, mtime, size FROM files")}

        removed = [p for p in known if p not in on_disk]
        changed = [p for p, sig in on_disk.items() if known.get(p) != sig]
        for p in removed + changed:
            self.db.execute("DELETE FROM chunks WHERE path = ?", (p,))
            self.db.execute("DELETE FROM files WHERE path = ?", (p,))
        for p in changed:
            text = (self.root / p).read_text(encoding="utf-8", errors="replace")
            for c in chunk_markdown(p, text):
                self.db.execute(
                    "INSERT INTO chunks (heading, text, path, start, end) VALUES (?, ?, ?, ?, ?)",
                    (c.heading, c.text, c.path, c.start, c.end),
                )
            mtime, size = on_disk[p]
            self.db.execute("INSERT INTO files VALUES (?, ?, ?)", (p, mtime, size))
        self.db.commit()
        return {"indexed": len(changed), "removed": len(removed), "files": len(on_disk)}

    def query(self, terms: str, module: str | None = None, include_archived: bool = False, limit: int = 8) -> list[dict]:
        words = re.findall(r"\w+", terms, flags=re.UNICODE)
        if not words:
            return []
        quoted = ['"' + w.replace('"', "") + '"' for w in words]
        # All words first; if nothing matches, any word.
        for joiner in (" AND ", " OR "):
            rows = self._match(joiner.join(quoted), module, include_archived, limit)
            if rows:
                return rows
        return []

    def _match(self, match: str, module: str | None, include_archived: bool, limit: int) -> list[dict]:
        sql = (
            "SELECT path, start, end, heading, snippet(chunks, 1, '[', ']', ' ... ', 12) "
            "FROM chunks WHERE chunks MATCH ?"
        )
        args: list = [match]
        if module:
            sql += " AND path LIKE ?"
            args.append(module.rstrip("/") + "/%")
        if not include_archived:
            sql += " AND path NOT LIKE ?"
            args.append(ARCHIVE_DIR + "/%")
        sql += " ORDER BY bm25(chunks, 3.0, 1.0) LIMIT ?"
        args.append(limit)
        return [
            {"path": r[0], "start": r[1], "end": r[2], "heading": r[3], "snippet": " ".join(r[4].split())}
            for r in self.db.execute(sql, args)
        ]

    def stats(self) -> dict:
        files = self.db.execute("SELECT COUNT(*) FROM files").fetchone()[0]
        chunks = self.db.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
        by_top: dict[str, int] = {}
        for (path,) in self.db.execute("SELECT path FROM files"):
            top = path.split("/")[0] if "/" in path else "(root)"
            if top == "life" and path.count("/") >= 2:
                top = "/".join(path.split("/")[:2])
            by_top[top] = by_top.get(top, 0) + 1
        return {"files": files, "chunks": chunks, "by_folder": dict(sorted(by_top.items()))}

    def doctor(self) -> list[str]:
        problems = []
        indexed = {r[0] for r in self.db.execute("SELECT path FROM files")}
        chunked = {r[0] for r in self.db.execute("SELECT DISTINCT path FROM chunks")}
        for p in sorted(chunked - indexed):
            problems.append(f"orphan chunks for {p}")
        for p in sorted(indexed):
            if not (self.root / p).exists():
                problems.append(f"indexed file missing on disk: {p}")
        return problems


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    # Global options may come before or after the command.
    root_args: list[str] = []
    if "--root" in argv:
        i = argv.index("--root")
        root_args = argv[i : i + 2]
        del argv[i : i + 2]
    # A command word is a command only when nothing but flags follows it, so
    # `os-search doctor appointment` searches. Use `query` to search one such word:
    # `os-search query doctor`.
    commands = {"reindex", "stats", "doctor"}
    is_command = bool(argv) and (
        argv[0] == "query"
        or argv[0] in {"-h", "--help"}
        or (argv[0] in commands and all(a.startswith("-") for a in argv[1:]))
    )
    if not is_command:
        argv.insert(0, "query")
    argv = root_args + argv

    parser = argparse.ArgumentParser(prog="os-search", description=__doc__)
    parser.add_argument("--root", help="OS repo root (default: two folders above this tool)")
    sub = parser.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("query", help="search (the default command)")
    q.add_argument("terms", nargs="+")
    q.add_argument("--module", help="limit to a path prefix, e.g. life/health")
    q.add_argument("--include-archived", action="store_true")
    q.add_argument("--limit", type=int, default=8)
    q.add_argument("--json", action="store_true")
    r = sub.add_parser("reindex", help="sync the index with the files")
    r.add_argument("--full", action="store_true", help="rebuild from scratch")
    sub.add_parser("stats", help="file and chunk counts")
    sub.add_parser("doctor", help="check the index for problems")
    args = parser.parse_args(argv)

    index = Index(find_root(args.root))
    if args.cmd == "reindex":
        print(json.dumps(index.reindex(full=args.full)))
        return 0
    if args.cmd == "stats":
        index.reindex()
        print(json.dumps(index.stats(), indent=2))
        return 0
    if args.cmd == "doctor":
        problems = index.doctor()
        print("ok" if not problems else "\n".join(problems))
        return 1 if problems else 0

    index.reindex()  # freshness is checked at query time
    hits = index.query(" ".join(args.terms), args.module, args.include_archived, args.limit)
    if args.json:
        print(json.dumps(hits, indent=2))
    elif not hits:
        print("no results")
    else:
        for h in hits:
            print(f"{h['path']}:L{h['start']}-{h['end']}  {h['heading']}")
            print(f"    {h['snippet']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
