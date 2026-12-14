"""Durable queue operations used by the ingest-inbox skill."""

import argparse
import fcntl
import json
import re
import tempfile
from pathlib import Path

from source_ingest import ConversionError, DetectionError

from .capture import capture, titled_path
from .inbox import entries, update, url_for
from .pages import SCHEMAS, candidates, metadata, validate
from .storage import atomic, digest, fingerprint, inside, load, save
from .zotero import Zotero
from .zotero_queue import (
    bibliographic_url, bundle_metadata, import_collection, import_index, match_import,
    reference_for, retained_attachment,
)


class Batch:
    def __init__(self, root):
        self.root = root.resolve()
        self.queue = inside(self.root, "inbox/inbox.md")
        self.wiki = inside(self.root, "wiki")
        self.state = inside(self.root, ".ai-wiki")
        self.state.mkdir(exist_ok=True)
        self.journal = self.state / "publishing.json"

    def pending(self):
        return [key for _, match, key in entries(self.queue.read_bytes().decode()) if match[2] == " "]

    def recover(self):
        if not self.journal.exists():
            return
        job = load(self.journal)
        try:
            if job["key"] not in self.pending():
                # A previous run may have completed the queue write just before exiting.
                finished = any(key == job["key"] and match[2] == "x"
                               for _, match, key in entries(self.queue.read_bytes().decode()))
                if finished:
                    self.journal.unlink()
                    return
                raise ValueError("Original queue entry was edited")
            for name, edit in job["writes"].items():
                target = inside(self.wiki, name)
                current = fingerprint(target)
                if current not in {edit["before"], edit["after"]}:
                    raise ValueError(f"Concurrent edit in {name}")
            for name, edit in job["writes"].items():
                target = inside(self.wiki, name)
                current = fingerprint(target)
                if current == edit["after"]:
                    continue
                if current != edit["before"]:
                    raise ValueError(f"Concurrent edit in {name}")
                if edit["after"] is None:
                    target.unlink()
                else:
                    atomic(target, edit["text"].encode())
            update(self.queue, job["key"], "x")
        except ValueError as error:
            save(self.state / job["ticket"] / "conflict.json", job)
            if job["key"] in self.pending():
                update(self.queue, job["key"], "!", f"{error}. Retained draft {job['ticket']}")
            self.journal.unlink()
            return
        self.journal.unlink()

    def next(self):
        for key in self.pending():
            try:
                reference = reference_for(key[0])
                if reference:
                    citation = bundle_metadata(self.root, reference)
                    pdf = retained_attachment(self.root, reference, citation)
                    url = bibliographic_url(citation)
                    status, existing = match_import(import_index(self.root, ""), reference,
                                                    citation.get("doi"))
                    if status == "conflict":
                        raise ValueError(existing)
                    if status == "filed":
                        update(self.queue, key, "x")
                        continue
                    source = capture(self.root, reference, local_pdf=pdf, source_url=url, zotero=citation)
                else:
                    url = url_for(key[0])
                    source = capture(self.root, url)
                body = source.relative_to(self.wiki).as_posix()
                paper = load((self.wiki / body).with_suffix(".json")).get("paper")
                if paper:
                    page = inside(self.wiki, paper)
                    validate(self.wiki, {paper: page.read_text()}, paper, body, url,
                             zotero_item=reference, doi=citation.get("doi") if reference else None)
                    update(self.queue, key, "x")
                    continue
                work = Path(tempfile.mkdtemp(prefix="entry-", dir=self.state))
                stage = work / "pages"
                stage.mkdir()
                base = {p.relative_to(self.wiki).as_posix(): fingerprint(p)
                        for folder in SCHEMAS for p in (self.wiki / folder).glob("*.md")}
                job = {"ticket": work.name, "key": key, "url": url, "capture": body}
                if reference:
                    job.update(source=reference, zotero=citation)
                    if status == "stub":
                        job["paper_match"] = existing
                save(work / "entry.json", {**job, "base": base})
                return {**job, "stage": str(stage)}
            except (ConversionError, DetectionError, ValueError, RuntimeError, OSError) as error:
                update(self.queue, key, "!", str(error))
        return {"done": True}

    def finish(self, ticket, paper=None, reason=None):
        if not ticket.startswith("entry-") or Path(ticket).name != ticket:
            raise ValueError("Invalid ticket")
        work = inside(self.state, ticket)
        job = load(work / "entry.json")
        if job["key"] not in self.pending():
            raise ValueError("This entry is no longer pending")
        if reason:
            update(self.queue, job["key"], "!", reason)
            return
        stage = work / "pages"
        pages = {}
        for path in stage.rglob("*"):
            name = path.relative_to(stage).as_posix()
            if inside(stage, name).is_file():
                pages[name] = path.read_text()
        zotero = job.get("zotero")
        if zotero and job.get("paper_match", paper) != paper:
            raise ValueError(f"Update the matched Paper page {job['paper_match']}")
        validate(self.wiki, pages, paper, job["capture"], job["url"],
                 zotero_item=job["source"] if zotero else None,
                 doi=zotero.get("doi") if zotero else None)
        body = inside(self.wiki, job["capture"])
        record = body.with_suffix(".json")
        provenance = load(record)
        data = body.read_bytes()
        if provenance["source"] != job.get("source", job["url"]) or digest(data) != provenance["sha256"]:
            raise ValueError("Capture changed during authorship")
        if zotero:
            retained_attachment(self.root, job["source"], zotero)
            if provenance.get("zotero") != zotero or provenance.get("source_url") != job["url"]:
                raise ValueError("Zotero provenance changed during authorship")
        title = metadata(pages[paper]).get("title") or Path(paper).stem
        final = titled_path(body.parent, title, current=body)
        if final != body:
            old_link = "[[Sources/" + body.stem
            new_link = "[[Sources/" + final.stem
            pattern = re.escape(old_link) + r"(?=[\]|#])"
            pages = {name: re.sub(pattern, lambda _: new_link, text) for name, text in pages.items()}
        writes = {name: {"before": job["base"].get(name), "after": digest(text.encode()), "text": text}
                  for name, text in pages.items()}
        if final != body:
            writes[final.relative_to(self.wiki).as_posix()] = {
                "before": None, "after": digest(data), "text": data.decode()
            }
            for old in (body, record):
                writes[old.relative_to(self.wiki).as_posix()] = {
                    "before": fingerprint(old), "after": None, "text": None
                }
        provenance["paper"] = paper
        record_text = json.dumps(provenance, indent=2) + "\n"
        final_record = final.with_suffix(".json")
        writes[final_record.relative_to(self.wiki).as_posix()] = {
            "before": fingerprint(final_record), "after": digest(record_text.encode()), "text": record_text
        }
        save(self.journal, {**job, "paper": paper, "writes": writes})
        self.recover()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("next")
    importer = commands.add_parser("import-zotero", help="Preview or queue a Zotero collection")
    importer.add_argument("--collection-key", help="Use this collection key instead of AI Wiki")
    importer.add_argument("--enqueue", action="store_true", help="Retain PDFs and append to the inbox")
    search = commands.add_parser("matches")
    search.add_argument("folder", choices=SCHEMAS)
    search.add_argument("name")
    for field in ["doi", "url", "author", "year"]:
        search.add_argument("--" + field)
    publish = commands.add_parser("publish")
    publish.add_argument("ticket")
    publish.add_argument("paper")
    park = commands.add_parser("park")
    park.add_argument("ticket")
    park.add_argument("reason")
    args = parser.parse_args()
    if args.command == "matches":
        print(json.dumps(candidates(args.root.resolve() / "wiki", args.folder, args.name,
                                    args.doi, args.url, args.author, args.year)))
        return
    if args.command == "import-zotero":
        try:
            papers = list(Zotero().papers(args.collection_key))
            root = args.root.resolve()
            if args.enqueue:
                batch = Batch(root)
                with (batch.state / "writer.lock").open("a") as lock:
                    fcntl.flock(lock, fcntl.LOCK_EX)
                    batch.recover()
                    result = import_collection(root, papers, enqueue=True)
            else:
                result = import_collection(root, papers)
        except (ValueError, OSError) as error:
            parser.exit(1, f"import-zotero: {error}\n")
        print(json.dumps(result))
        return
    batch = Batch(args.root)
    with (batch.state / "writer.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        batch.recover()
        if args.command == "next":
            print(json.dumps(batch.next()))
        elif args.command == "publish":
            batch.finish(args.ticket, paper=args.paper)
        else:
            batch.finish(args.ticket, reason=args.reason)


if __name__ == "__main__":
    main()
