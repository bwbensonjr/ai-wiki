import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from source_ingest import ConversionError, ConversionResult

from ai_wiki import __main__ as runner
from ai_wiki.capture import capture
from ai_wiki.inbox import entries, url_for
from ai_wiki.pages import validate
from ai_wiki.storage import load

REPO = Path(__file__).resolve().parents[1]
URL = "https://example.org/paper.pdf"
PAPER = "Papers/Example.md"


class BatchTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        shutil.copytree(REPO / "wiki", self.root / "wiki")
        (self.root / "inbox").mkdir()
        self.batch = runner.Batch(self.root)
        self.batch.queue.write_text(f"- [ ] Paper - {URL}\n")
        result = ConversionResult("# Example\n\nPaper text.", "Example", URL, "docling", "pdf", "manual")
        mock = patch("ai_wiki.capture.convert", return_value=result)
        self.convert = mock.start()
        self.addCleanup(mock.stop)

    def draft(self, job):
        stage = Path(job["stage"])
        source = Path(job["capture"]).with_suffix("").as_posix()
        pages = {
            PAPER: f"---\nentities: [\"[[Meta/Entities/Paper]]\"]\nsource_url: {URL}\n---\n"
                   f"# Example\n\n[[{source}]] lists [[People/Researcher]] in its byline.\n",
            "People/Researcher.md": "---\nentities: [\"[[Meta/Entities/Person]]\"]\n---\n"
                                    "[[Papers/Example]] names this author.\n",
        }
        for name, text in pages.items():
            path = stage / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        return pages

    def test_checklist_format(self):
        sample = "- [ ] Proceedings - Million-Element - A. Name - https://example.org/a.pdf\n"
        for i, (_, _, key) in enumerate(entries(sample * 2)):
            self.assertEqual(key, [sample[6:].rstrip(), i])
            self.assertEqual(url_for(key[0]), "https://example.org/a.pdf")
        with self.assertRaises(ValueError):
            url_for("Missing URL")

    def test_capture_routes_and_cache(self):
        local = self.root / "inbox/paper.pdf"
        local.write_bytes(b"original")
        body = capture(self.root, URL)
        self.assertEqual(body.name, "Example.md")
        self.convert.assert_called_once_with(local, source_url=URL)
        self.assertEqual(local.read_bytes(), b"original")
        self.assertEqual(body.read_text(), self.convert.return_value.markdown)
        self.assertEqual(load(body.with_suffix(".json"))["local_copy"], "inbox/paper.pdf")
        capture(self.root, URL)
        self.assertEqual(self.convert.call_count, 1)
        remote = "https://example.org/other.pdf"
        other = capture(self.root, remote)
        self.assertEqual(other.name, "Example (2).md")
        self.assertEqual(capture(self.root, remote), other)
        self.convert.assert_called_with(remote)

    def test_verified_title_replaces_converter_heading(self):
        self.convert.return_value.title = "Abstract"
        job = self.batch.next()
        pages = self.draft(job)
        draft = Path(job["stage"]) / PAPER
        draft.write_text(pages[PAPER].replace("source_url:", "title: \"An Example: Part I\"\nsource_url:")
                         + "[[Sources/Abstract|full text]]\n")
        self.batch.finish(job["ticket"], paper=PAPER)
        body = capture(self.root, URL)
        self.assertEqual(body.name, "An Example - Part I.md")
        self.assertEqual(body.read_bytes(), self.convert.return_value.markdown.encode())
        self.assertFalse((body.parent / "Abstract.json").exists())
        self.assertFalse((body.parent / "Abstract.md").exists())
        text = (self.batch.wiki / PAPER).read_text()
        self.assertIn("[[Sources/An Example - Part I]]", text)
        self.assertIn("[[Sources/An Example - Part I|full text]]", text)
        self.batch.queue.write_text(f"- [ ] Same URL - {URL}\n")
        self.assertEqual(self.batch.next(), {"done": True})
        self.assertIn("[x]", self.batch.queue.read_text())
        self.convert.assert_called_once()

    def test_unusable_results(self):
        for text in ["", "# Access Denied\nLogin required."]:
            self.convert.return_value.markdown = text
            with self.assertRaises(ValueError):
                capture(self.root, URL)

    def test_validate_links(self):
        job = self.batch.next()
        pages = self.draft(job)
        for bad in ["[[Concepts/Missing]]", "[[Meta/Entities/Unknown]]"]:
            with self.assertRaises(ValueError):
                validate(self.batch.wiki, {**pages, PAPER: pages[PAPER] + bad}, PAPER, job["capture"], URL)

    def test_mixed_batch_and_duplicates(self):
        line = self.batch.queue.read_text()
        self.batch.queue.write_text("- [ ] bad\n- [ ] https://example.org/fail\n" + line)
        self.convert.side_effect = [ConversionError("offline"), self.convert.return_value]
        job = self.batch.next()
        self.draft(job)
        with self.batch.queue.open("a") as queue:
            queue.write(line)
        self.batch.finish(job["ticket"], paper=PAPER)
        self.assertEqual(self.batch.next(), {"done": True})
        self.assertEqual(self.batch.next(), {"done": True})
        queue = self.batch.queue.read_text()
        self.assertEqual(queue.count("[!]"), 2)
        self.assertEqual(queue.count("[x]"), 2)
        self.assertIn("offline", queue)
        self.assertEqual(self.convert.call_count, 2)

    def test_recover_interruption(self):
        job = self.batch.next()
        pages = self.draft(job)
        real_atomic = runner.atomic

        def interrupt(path, data):
            real_atomic(path, data)
            raise KeyboardInterrupt

        with patch.object(runner, "atomic", side_effect=interrupt), self.assertRaises(KeyboardInterrupt):
            self.batch.finish(job["ticket"], paper=PAPER)
        self.assertTrue(self.batch.journal.exists())
        self.batch.recover()
        for name, text in pages.items():
            self.assertEqual((self.batch.wiki / name).read_text(), text)
        self.assertIn("[x]", self.batch.queue.read_text())

    def test_concurrent_manual_edit(self):
        job = self.batch.next()
        pages = self.draft(job)
        target = self.batch.wiki / PAPER
        target.parent.mkdir(exist_ok=True)
        target.write_text("Manual edit\n")
        self.batch.finish(job["ticket"], paper=PAPER)
        self.assertEqual(target.read_text(), "Manual edit\n")
        self.assertIn("[!]", self.batch.queue.read_text())
        self.assertFalse((self.batch.wiki / "People/Researcher.md").exists())
        self.assertTrue((Path(job["stage"]).parent / "conflict.json").exists())

    def test_reconcile_then_promote_without_losing_history(self):
        from ai_wiki.pages import candidates

        wiki = self.batch.wiki
        (wiki / "Papers").mkdir(exist_ok=True)
        (wiki / "People").mkdir(exist_ok=True)
        (wiki / "Organizations").mkdir(exist_ok=True)
        stub = wiki / PAPER
        stub.write_text("---\nentities: [\"[[Meta/Entities/Paper]]\"]\nyear: 1980\n"
                        "authors: [Researcher]\n---\nIdentified in an earlier bibliography.\n")
        person = wiki / "People/Researcher.md"
        old = ("---\nentities: [\"[[Meta/Entities/Person]]\"]\naliases: [R.]\n---\n"
               "[[Papers/Earlier]] lists [[Organizations/First]].\n")
        person.write_text(old)
        (wiki / "People/Other.md").write_text(old)
        for org in ["First", "Second"]:
            (wiki / f"Organizations/{org}.md").write_text(
                "---\nentities: [\"[[Meta/Entities/Organization]]\"]\n---\n" + org
            )
        earlier = wiki / "Papers/Earlier.md"
        earlier.write_text("---\nentities: [\"[[Meta/Entities/Paper]]\"]\n---\n"
                           "Cites [[Papers/Example]]. Unresolved initials: R.\n")
        self.assertEqual(len(candidates(wiki, "People", "R.")), 2)
        match, = candidates(wiki, "Papers", "Example", author="Researcher", year="1980")
        self.assertEqual(match, {"path": PAPER, "basis": "title, author and year"})
        job = self.batch.next()
        self.draft(job)
        stage = Path(job["stage"])
        (stage / "People/Researcher.md").write_text(old + "[[Papers/Example]] lists [[Organizations/Second]].\n")
        paper = stage / PAPER
        paper.write_text(stub.read_text().replace("---\nIdentified", f"source_url: {URL}\n---\nIdentified")
                         + paper.read_text().split("# Example", 1)[1])
        self.batch.finish(job["ticket"], paper=match["path"])
        self.assertIn("earlier bibliography", stub.read_text())
        self.assertIn("[[Papers/Example]]", earlier.read_text())
        self.assertIn("Unresolved initials: R.", earlier.read_text())
        self.assertIn("[[Organizations/First]]", person.read_text())
        self.assertIn("[[Organizations/Second]]", person.read_text())
