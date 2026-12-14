import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from ai_wiki.zotero import LIBRARY, Zotero


COLLECTION = {"key": "COLLECT1", "library": {"id": 42}, "data": {"name": "AI Wiki"}}
ITEM = {
    "key": "PAPER001",
    "data": {"itemType": "journalArticle", "title": "An Example", "date": "2025-01",
             "DOI": "10.1234/example", "publicationTitle": "Journal",
             "creators": [{"creatorType": "author", "firstName": "A.", "lastName": "Author"}]},
}
ATTACHMENT = {"data": {"key": "ATTACH01", "itemType": "attachment",
                       "contentType": "application/pdf", "title": "Article"}}


class ZoteroTests(unittest.TestCase):
    def fixture(self, path, **overrides):
        responses = {
            "/collections": [COLLECTION],
            "/collections/COLLECT1": COLLECTION,
            "/collections/COLLECT1/items/top": [ITEM, ATTACHMENT],
            "/items/PAPER001/children": [ATTACHMENT],
            "/items/ATTACH01/file": path,
            **overrides,
        }

        def request(method, target, headers):
            self.assertEqual(method, "GET")
            self.assertEqual(headers["Zotero-API-Version"], "3")
            value = responses[target.removeprefix(LIBRARY)]
            if isinstance(value, Path):
                connection.getresponse.return_value = Mock(
                    status=302, getheader=Mock(return_value=value.as_uri()))
            elif isinstance(value, int):
                connection.getresponse.return_value = Mock(status=value)
            else:
                connection.getresponse.return_value = Mock(status=200, read=Mock(
                    return_value=json.dumps(value).encode()))

        connection = Mock()
        connection.request.side_effect = request
        return patch("ai_wiki.zotero.HTTPConnection", return_value=connection)

    def test_import_by_name_and_key(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "Paper Copy.pdf")
            path.write_bytes(b"%PDF-1.7\n")
            with self.fixture(path):
                record, = Zotero().papers()
                self.assertEqual(list(Zotero().papers("COLLECT1")), [record])
            metadata, attachment, error = record
            self.assertEqual(attachment, path)
            self.assertIsNone(error)
            self.assertEqual(metadata["library"], "42")
            self.assertEqual(metadata["attachment_key"], "ATTACH01")
            self.assertEqual(metadata["authors"], ["A. Author"])
            self.assertEqual(metadata["year"], 2025)

    def test_collection_failures(self):
        for collections, reason in [
            ([], "No Zotero collection"),
            (403, "Enable local access"),
            ([COLLECTION, COLLECTION], "Multiple Zotero collections"),
        ]:
            with self.subTest(reason=reason), self.fixture(None, **{"/collections": collections}):
                with self.assertRaisesRegex(ValueError, reason):
                    list(Zotero().papers())

    def test_attachment_failures(self):
        for children, reason in [
            ([], "No PDF"),
            ([ATTACHMENT, ATTACHMENT], "Multiple PDF"),
            ([ATTACHMENT], "missing from disk"),
        ]:
            with self.subTest(reason=reason), self.fixture(Path("/missing.pdf"), **{
                "/items/PAPER001/children": children,
            }):
                (_, attachment, error), = Zotero().papers()
                self.assertIsNone(attachment)
                self.assertIn(reason, error)


class IdentityTests(unittest.TestCase):
    def test_doi_normalization_and_candidate_lookup(self):
        from ai_wiki.doi import normalize_doi
        from ai_wiki.pages import candidates

        self.assertEqual(normalize_doi(" https://doi.org/10.1234/Foo%2FBar "),
                         "10.1234/foo/bar")
        self.assertEqual(normalize_doi("doi:10.1234/Foo%23"), "10.1234/foo%23")
        self.assertIsNone(normalize_doi("https://example.com/10.1234/Foo"))
        with tempfile.TemporaryDirectory() as directory:
            wiki = Path(directory)
            (wiki / "Papers").mkdir()
            (wiki / "Papers/Example.md").write_text("---\ndoi: 10.1234/EXAMPLE\n---\n")
            match, = candidates(wiki, "Papers", "Different title",
                                doi="https://doi.org/10.1234/example")
            self.assertEqual(match["basis"], "DOI")

    def test_queue_states_and_conflicting_doi(self):
        from ai_wiki.storage import save
        from ai_wiki.zotero_queue import bundle_at, import_index, match_import

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            ref = "zotero:42/PAPER001"
            bundle = bundle_at(root, ref)
            save(bundle / "paper.json", {"library": "42", "item_key": "PAPER001"})
            index = import_index(root, f"- [!] Example {ref}\n")
            self.assertEqual(match_import(index, ref, None)[0], "queued")
            save(bundle / "paper.json", {"library": "42", "item_key": "PAPER001",
                                         "doi": "10.1234/example"})
            index = import_index(root, f"- [x] Example {ref}\n")
            self.assertEqual(match_import(index, ref, "10.1234/other")[0], "conflict")
            self.assertEqual(match_import(index, "zotero:42/PAPER002", "10.1234/example")[0],
                             "queued")

    def test_citation_stub_and_filed_paper(self):
        from ai_wiki.zotero_queue import import_index, match_import

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            paper = root / "wiki/Papers/Example.md"
            paper.parent.mkdir(parents=True)
            frontmatter = "---\ndoi: https://doi.org/10.1234/EXAMPLE\n---\n"
            paper.write_text(frontmatter)
            ref = "zotero:42/PAPER002"
            doi = "10.1234/example"
            self.assertEqual(match_import(import_index(root, ""), ref, doi),
                             ("stub", "Papers/Example.md"))
            source = root / "wiki/Sources/Example.md"
            source.parent.mkdir()
            source.write_text("Text")
            paper.write_text(frontmatter + "[[Sources/Example]]")
            self.assertEqual(match_import(import_index(root, ""), ref, doi),
                             ("filed", "Papers/Example.md"))


class ZoteroCommandCase(unittest.TestCase):
    def setUp(self):
        from ai_wiki import __main__ as runner

        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.queue = self.root / "inbox/inbox.md"
        self.queue.parent.mkdir()
        self.queue.write_text("# Inbox\n\n- [ ] Manual https://example.org/old.pdf\n")
        self.pdf = self.root / "test.pdf"
        self.pdf.write_bytes(b"%PDF-1.7\n")
        self.runner = runner
        self.papers = [
            ({"library": "42", "collection_key": "COLLECT1", "item_key": f"PAPER00{n}",
              "attachment_key": f"ATTACH0{n}", "title": f"Paper {n}"}, self.pdf, None)
            for n in range(1, 4)
        ]

    def command(self, *options):
        from contextlib import redirect_stdout
        from io import StringIO

        output = StringIO()
        args = ["ai_wiki", "--root", str(self.root), "import-zotero", *options]
        with patch("sys.argv", args), patch.object(self.runner.Zotero, "papers",
                                                  side_effect=lambda key: iter(self.papers)):
            with redirect_stdout(output):
                self.runner.main()
        return json.loads(output.getvalue())["items"]


class ImportCommandTests(ZoteroCommandCase):
    def test_preview_enqueue_and_repeat(self):
        original = self.queue.read_bytes()
        self.assertEqual([item["status"] for item in self.command()], ["ready"] * 3)
        self.assertEqual(self.queue.read_bytes(), original)
        self.assertFalse((self.root / "inbox/zotero").exists())
        self.assertFalse((self.root / ".ai-wiki").exists())
        self.assertEqual([item["status"] for item in self.command("--enqueue")], ["queued"] * 3)
        self.assertTrue((self.root / ".ai-wiki/writer.lock").exists())
        self.assertEqual(len(list((self.root / "inbox/zotero").rglob("*.pdf"))), 3)
        self.assertEqual([item["status"] for item in self.command("--enqueue")], ["already_queued"] * 3)
        self.assertEqual(self.queue.read_bytes().count(b"zotero:"), 3)
        self.assertTrue(self.queue.read_bytes().startswith(original))

    def test_retry_after_concurrent_manual_append(self):
        from ai_wiki import zotero_queue

        replace = zotero_queue.replace_queue

        def concurrent_edit(queue, original, text):
            with queue.open("a") as file:
                file.write("Manual edit\n")
            replace(queue, original, text)

        with patch.object(zotero_queue, "replace_queue", side_effect=concurrent_edit):
            with patch("sys.stderr"), self.assertRaises(SystemExit) as exit_status:
                self.command("--enqueue")
        self.assertEqual(exit_status.exception.code, 1)
        copies = list((self.root / "inbox/zotero").rglob("*.pdf"))
        self.assertEqual(len(copies), 3)
        inodes = [copy.stat().st_ino for copy in copies]
        self.assertNotIn("zotero:", self.queue.read_text())
        self.assertEqual([item["status"] for item in self.command("--enqueue")], ["queued"] * 3)
        self.assertEqual([copy.stat().st_ino for copy in copies], inodes)
        self.assertIn("Manual edit\n", self.queue.read_text())


class RetainedPdfTests(ZoteroCommandCase):
    def test_capture_uses_retained_attachment_without_zotero(self):
        from source_ingest import ConversionResult

        self.command("--enqueue")
        self.pdf.unlink()
        batch = self.runner.Batch(self.root)
        batch.queue.write_text("- [ ] Paper 1 - zotero:42/PAPER001\n")
        result = ConversionResult("# Paper 1\n\nText.", "Paper 1", "", "docling", "pdf", "manual")
        with patch.object(self.runner.Zotero, "request", side_effect=AssertionError("Zotero is closed")):
            with patch("ai_wiki.capture.convert", return_value=result) as convert:
                job = batch.next()
        copy = self.root / "inbox/zotero/42/PAPER001/ATTACH01.pdf"
        convert.assert_called_once_with(copy, source_url=None)
        self.assertEqual(job["source"], "zotero:42/PAPER001")
        self.assertIsNone(job["url"])
        self.assertTrue((batch.wiki / job["capture"]).is_file())

    def test_missing_and_changed_pdfs_park_and_continue(self):
        from source_ingest import ConversionResult

        self.command("--enqueue")
        batch = self.runner.Batch(self.root)
        batch.queue.write_text("\n".join(batch.queue.read_text().splitlines()[3:]) + "\n")
        (self.root / "inbox/zotero/42/PAPER001/ATTACH01.pdf").unlink()
        (self.root / "inbox/zotero/42/PAPER002/ATTACH02.pdf").write_bytes(b"%PDF-1.7\nchanged")
        result = ConversionResult("# Paper 3\n\nText.", "Paper 3", "", "docling", "pdf", "manual")
        with patch("ai_wiki.capture.convert", return_value=result) as convert:
            job = batch.next()
        convert.assert_called_once()
        self.assertEqual(job["source"], "zotero:42/PAPER003")
        self.assertEqual(batch.queue.read_text().count("[!]"), 2)
        self.assertIn("PDF is missing", batch.queue.read_text())
        self.assertIn("PDF has changed", batch.queue.read_text())


class ZoteroPublishTests(ZoteroCommandCase):
    def test_promote_doi_stub_and_recover_publish(self):
        from source_ingest import ConversionResult
        from ai_wiki.storage import load

        self.papers[0][0]["doi"] = "https://doi.org/10.1234/FIRST"
        self.papers = self.papers[:1]
        paper = self.root / "wiki/Papers/Earlier Citation.md"
        paper.parent.mkdir(parents=True)
        stub = "---\nentities: ['[[Meta/Entities/Paper]]']\ndoi: 10.1234/FIRST\n---\nEarlier citation.\n"
        paper.write_text(stub)
        schema = self.root / "wiki/Meta/Entities/Paper.md"
        schema.parent.mkdir(parents=True)
        schema.write_text("Schema")
        self.assertEqual(self.command()[0]["paper"], "Papers/Earlier Citation.md")
        self.command("--enqueue")
        self.queue.write_text("- [ ] Paper 1 - zotero:42/PAPER001\n")
        batch = self.runner.Batch(self.root)
        result = ConversionResult("# Paper 1\n\nText.", "Paper 1", "", "docling", "pdf", "manual")
        with patch("ai_wiki.capture.convert", return_value=result) as convert:
            job = batch.next()
        self.assertEqual(job["paper_match"], "Papers/Earlier Citation.md")
        self.assertEqual(job["zotero"]["doi"], "10.1234/first")
        draft = Path(job["stage"]) / job["paper_match"]
        draft.parent.mkdir()
        source = Path(job["capture"]).with_suffix("").as_posix()
        text = stub.replace("doi: 10.1234/FIRST", "doi: 10.1234/first\n"
                            "source_url: https://doi.org/10.1234/first\n"
                            "zotero_item: zotero:42/PAPER001") + f"\n[[{source}]]\n"
        draft.write_text(text.replace("doi: 10.1234/first", "doi: 10.1234/wrong"))
        with self.assertRaisesRegex(ValueError, "normalized DOI"):
            batch.finish(job["ticket"], job["paper_match"])
        draft.write_text(text)
        original = self.runner.atomic

        def interrupt(path, data):
            original(path, data)
            raise KeyboardInterrupt

        with patch.object(self.runner, "atomic", side_effect=interrupt), self.assertRaises(KeyboardInterrupt):
            batch.finish(job["ticket"], job["paper_match"])
        batch.recover()
        self.assertEqual(paper.read_text(), text.replace("[[Sources/Paper 1]]", "[[Sources/Earlier Citation]]"))
        record = load(self.root / "wiki/Sources/Earlier Citation.json")
        self.assertEqual(record["zotero"]["attachment_key"], "ATTACH01")
        self.assertEqual(record["zotero"]["doi"], "10.1234/first")
        self.assertEqual(record["paper"], job["paper_match"])
        self.assertEqual(self.command()[0]["status"], "already_filed")
        self.assertEqual(batch.next(), {"done": True})
        self.assertEqual(len(list(paper.parent.glob("*.md"))), 1)
        self.assertEqual(len(list((self.root / "wiki/Sources").glob("*.md"))), 1)
        convert.assert_called_once()

    def test_publish_without_doi_or_source_url(self):
        from source_ingest import ConversionResult
        from ai_wiki.pages import metadata
        from ai_wiki.storage import load

        self.papers = self.papers[:1]
        self.command("--enqueue")
        self.queue.write_text("- [ ] Paper 1 - zotero:42/PAPER001\n")
        schema = self.root / "wiki/Meta/Entities/Paper.md"
        schema.parent.mkdir(parents=True)
        schema.write_text("Schema")
        result = ConversionResult("# Paper 1\n\nText.", "Paper 1", "", "docling", "pdf", "manual")
        batch = self.runner.Batch(self.root)
        with patch("ai_wiki.capture.convert", return_value=result):
            job = batch.next()
        paper = "Papers/Paper 1.md"
        draft = Path(job["stage"]) / paper
        draft.parent.mkdir()
        draft.write_text("---\nentities: ['[[Meta/Entities/Paper]]']\n"
                         "zotero_item: zotero:42/PAPER001\n---\n[[Sources/Paper 1]]\n")
        batch.finish(job["ticket"], paper)
        fields = metadata((batch.wiki / paper).read_text())
        self.assertNotIn("doi", fields)
        self.assertNotIn("source_url", fields)
        record = load(batch.wiki / "Sources/Paper 1.json")
        self.assertIsNone(record["source_url"])
        self.assertEqual(record["zotero"]["attachment_key"], "ATTACH01")
        self.assertEqual(batch.next(), {"done": True})
