import os
import re
import shutil
import tempfile
from pathlib import Path
from urllib.parse import quote, urlsplit

from .doi import normalize_doi
from .inbox import entries, replace_queue
from .pages import LINK, metadata
from .storage import file_digest, fingerprint, inside, load, save
from .zotero import zotero_key


REFERENCE = re.compile(r"zotero:([A-Za-z0-9_-]+/[A-Z0-9]{8})")


def bundle_identity(paper):
    return f"zotero:{paper['library']}/{paper['item_key']}"


def reference_for(citation):
    words = citation.rsplit(maxsplit=1)
    word = words[-1] if words else ""
    return word if REFERENCE.fullmatch(word) else None


def bundle_at(root, reference):
    match = REFERENCE.fullmatch(reference)
    if not match:
        raise ValueError("Invalid Zotero bundle reference")
    return inside(root, Path("inbox/zotero") / match[1])


def bundle_metadata(root, reference):
    bundle = bundle_at(root, reference)
    try:
        paper = load(inside(bundle, "paper.json"))
        if bundle_identity(paper) != reference:
            raise ValueError("Bundle identity does not match its queue reference")
        return paper
    except (OSError, ValueError, TypeError, KeyError) as error:
        raise ValueError(f"Could not read Zotero bundle {reference}: {error}") from error


def paper_doi(paper):
    return normalize_doi(paper.get("doi")) or normalize_doi(paper.get("source_url"))


def import_index(root, queue_text):
    wiki = root / "wiki"
    index = []
    for _, _, (citation, _) in entries(queue_text):
        reference = reference_for(citation)
        if reference:
            try:
                doi = paper_doi(bundle_metadata(root, reference))
            except ValueError:
                doi = None
        else:
            words = citation.rsplit(maxsplit=1)
            doi = normalize_doi(words[-1]) if words else None
        if reference or doi:
            index.append(("queued", citation, reference, doi))
    for path in sorted((wiki / "Papers").glob("*.md")):
        text = path.read_text()
        fields = metadata(text)
        reference = fields.get("zotero_item")
        doi = paper_doi(fields)
        if not (reference or doi):
            continue
        source_links = [link.split("|", 1)[0].split("#", 1)[0] for link in LINK.findall(text)]
        filed = any(Path(link).parent == Path("Sources") and (wiki / f"{link}.md").is_file()
                    for link in source_links)
        index.append(("filed" if filed else "stub", path.relative_to(wiki).as_posix(), reference, doi))
    return index


def match_import(index, reference, doi):
    item_matches = [record for record in index if record[2] == reference]
    doi_matches = [record for record in index if doi and record[3] == doi]
    if any(doi and item_doi and item_doi != doi for _, _, _, item_doi in item_matches):
        return "conflict", "The Zotero item is already associated with a different DOI"
    item_pages = {name for kind, name, _, _ in item_matches if kind != "queued"}
    doi_pages = {name for kind, name, _, _ in doi_matches if kind != "queued"}
    if len(item_pages | doi_pages) > 1:
        return "conflict", "Zotero item or DOI matches multiple Paper pages"
    for status in ("filed", "queued", "stub"):
        for kind, name, _, _ in item_matches + doi_matches:
            if kind == status:
                return status, name
    return "ready", None


def bibliographic_url(paper):
    url = (paper.get("source_url") or "").strip()
    try:
        parts = urlsplit(url)
        if parts.scheme in {"http", "https"} and parts.hostname:
            return url
    except ValueError:
        pass
    if paper.get("doi"):
        return "https://doi.org/" + quote(paper["doi"], safe="/")
    return None


def retained_attachment(root, reference, paper):
    bundle = bundle_at(root, reference)
    attachment = inside(bundle, f"{zotero_key(paper.get('attachment_key'))}.pdf")
    try:
        checksum = fingerprint(attachment)
    except OSError:
        raise ValueError(f"Retained Zotero PDF is unreadable for {reference}") from None
    if checksum is None:
        raise ValueError(f"Retained Zotero PDF is missing for {reference}")
    if checksum != paper.get("pdf_sha256"):
        raise ValueError(f"Retained Zotero PDF has changed for {reference}")
    return attachment


def store_bundle(root, reference, paper, attachment):
    target = bundle_at(root, reference)
    attachment_name = f"{zotero_key(paper.get('attachment_key'))}.pdf"
    paper = {**paper, "pdf_sha256": file_digest(attachment), "pdf": attachment_name}
    if target.exists():
        if (bundle_metadata(root, reference) != paper
                or file_digest(inside(target, attachment_name)) != paper["pdf_sha256"]):
            raise ValueError("A different retained bundle already exists")
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        staging = Path(temp) / "bundle"
        staging.mkdir()
        copy = staging / attachment_name
        with attachment.open("rb") as source, copy.open("wb") as retained:
            shutil.copyfileobj(source, retained)
            retained.flush()
            os.fsync(retained.fileno())
        if file_digest(copy) != paper["pdf_sha256"]:
            raise ValueError("PDF attachment changed during import")
        save(staging / "paper.json", paper)
        staging.rename(target)


def import_collection(root, papers, enqueue=False):
    queue = inside(root, "inbox/inbox.md")
    original = queue.read_bytes()
    text = original.decode()
    index = import_index(root, text)
    lines = []
    outcomes = []
    for paper, attachment, error in papers:
        outcome = {"title": paper["title"], "item_key": paper["item_key"]}
        outcomes.append(outcome)
        if error:
            outcome.update(status="skipped", reason=error)
            continue
        reference = bundle_identity(paper)
        doi = paper_doi(paper)
        url_doi = normalize_doi(paper.get("source_url"))
        if doi and url_doi and doi != url_doi:
            outcome.update(status="conflict", reason="Zotero DOI and source URL identify different DOIs")
            continue
        paper = {**paper, "doi": doi, "source_url": (paper.get("source_url") or "").strip() or None}
        status, match = match_import(index, reference, doi)
        if status == "conflict":
            outcome.update(status=status, reason=match)
            continue
        if status in {"queued", "filed"}:
            outcome.update(status=f"already_{status}", existing=match)
            continue
        if status == "stub":
            outcome["paper"] = match
        title = " ".join(paper["title"].replace("<", "&lt;").split())
        citation = f"{title} - {reference}"
        if enqueue:
            try:
                store_bundle(root, reference, paper, attachment)
            except (OSError, ValueError) as error:
                outcome.update(status="skipped", reason=str(error) if isinstance(error, ValueError)
                               else "Could not read the attachment or save its inbox bundle")
                continue
            lines.append(f"- [ ] {citation}")
        outcome["status"] = "queued" if enqueue else "ready"
        index.append(("queued", citation, reference, doi))
    if lines:
        newline = "\r\n" if "\r\n" in text else "\n"
        separator = newline if text and not text.endswith("\n") else ""
        replace_queue(queue, original, text + separator + newline.join(lines) + newline)
    return {"items": outcomes}
