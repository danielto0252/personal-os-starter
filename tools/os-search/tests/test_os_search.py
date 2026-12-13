import json
import io
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from os_search import Index, chunk_markdown, main  # noqa: E402


def write(root: Path, rel: str, text: str) -> None:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


class ChunkTests(unittest.TestCase):
    def test_sections_and_line_ranges(self):
        text = "intro line\n# A\na body\n## B\nb body\nmore b\n"
        chunks = chunk_markdown("x.md", text)
        self.assertEqual([(c.heading, c.start, c.end) for c in chunks], [("x", 1, 1), ("A", 2, 3), ("B", 4, 6)])

    def test_heading_inside_code_fence_is_ignored(self):
        text = "# Real\n```\n# not a heading\n```\nafter\n"
        chunks = chunk_markdown("x.md", text)
        self.assertEqual(len(chunks), 1)
        self.assertEqual((chunks[0].start, chunks[0].end), (1, 5))

    def test_empty_file(self):
        self.assertEqual(chunk_markdown("x.md", ""), [])


class IndexTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        write(self.root, "AGENTS.md", "# OS\nHouse rules here.\n")
        write(
            self.root,
            "life/pets/AGENTS.md",
            "# Pets\n\n## Medicines\nFlea and tick chew monthly, last given 2026-11-02.\n\n## Food\nKibble twice a day.\n",
        )
        write(self.root, "life/home/AGENTS.md", "# Home\n## Maintenance\nBoiler service yearly.\n")
        write(self.root, "archives/2025/kata-log 2025.md", "# Old\nBoiler was replaced.\n")
        write(self.root, ".agents/skills/kata/SKILL.md", "# Kata\nBoiler mention in a skill.\n")
        write(self.root, "_starter/README.md", "# Kit\nBoiler mention in the kit.\n")
        write(self.root, "import/notes.md", "# Import\nBoiler mention in an import.\n")

    def tearDown(self):
        self.tmp.cleanup()

    def test_query_returns_exact_range(self):
        idx = Index(self.root)
        idx.reindex()
        hits = idx.query("flea tick")
        self.assertEqual(hits[0]["path"], "life/pets/AGENTS.md")
        self.assertEqual((hits[0]["start"], hits[0]["end"]), (3, 5))
        self.assertEqual(hits[0]["heading"], "Medicines")
        lines = (self.root / "life/pets/AGENTS.md").read_text().splitlines()
        self.assertIn("Flea", "\n".join(lines[hits[0]["start"] - 1 : hits[0]["end"]]))

    def test_archives_and_skills_excluded_by_default(self):
        idx = Index(self.root)
        idx.reindex()
        paths = {h["path"] for h in idx.query("boiler")}
        self.assertEqual(paths, {"life/home/AGENTS.md"})
        paths = {h["path"] for h in idx.query("boiler", include_archived=True)}
        self.assertIn("archives/2025/kata-log 2025.md", paths)
        self.assertNotIn(".agents/skills/kata/SKILL.md", paths)

    def test_module_filter(self):
        idx = Index(self.root)
        idx.reindex()
        self.assertEqual(idx.query("boiler", module="life/pets"), [])

    def test_falls_back_to_any_word(self):
        idx = Index(self.root)
        idx.reindex()
        hits = idx.query("kibble zebra")
        self.assertEqual(hits[0]["heading"], "Food")

    def test_incremental_reindex_picks_up_edit_and_delete(self):
        idx = Index(self.root)
        idx.reindex()
        time.sleep(0.01)
        write(self.root, "life/home/AGENTS.md", "# Home\n## Car\nTyres rotated.\n")
        result = idx.reindex()
        self.assertEqual(result["indexed"], 1)
        self.assertEqual(idx.query("boiler"), [])
        self.assertEqual(idx.query("tyres")[0]["heading"], "Car")
        (self.root / "life/home/AGENTS.md").unlink()
        self.assertEqual(idx.reindex()["removed"], 1)
        self.assertEqual(idx.query("tyres"), [])
        self.assertEqual(idx.doctor(), [])

    def test_punctuation_in_query_is_safe(self):
        idx = Index(self.root)
        idx.reindex()
        self.assertEqual(idx.query('"); DROP TABLE chunks; --'), [])
        self.assertEqual(idx.query("***"), [])

    def test_cli_default_command_and_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["--root", str(self.root), "--json", "flea"])
        self.assertEqual(code, 0)
        hits = json.loads(buf.getvalue())
        self.assertEqual(hits[0]["path"], "life/pets/AGENTS.md")

    def test_command_words_search_when_followed_by_terms(self):
        write(self.root, "life/health/AGENTS.md", "# Health\n## Checkups\nDoctor appointment in March.\n")
        buf = io.StringIO()
        with redirect_stdout(buf):
            main(["--root", str(self.root), "--json", "doctor", "appointment"])
        self.assertEqual(json.loads(buf.getvalue())[0]["heading"], "Checkups")
        buf = io.StringIO()
        with redirect_stdout(buf):
            main(["--root", str(self.root), "query", "--json", "doctor"])
        self.assertEqual(json.loads(buf.getvalue())[0]["heading"], "Checkups")
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["doctor", "--root", str(self.root)])
        self.assertEqual((code, buf.getvalue().strip()), (0, "ok"))


if __name__ == "__main__":
    unittest.main()
